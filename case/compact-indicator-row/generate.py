"""Build the compact indicator-row case variants against the committed parent STEP files."""
import argparse
import csv
from itertools import combinations
import json
from math import dist, pi
from pathlib import Path

import build123d as b

ROOT = Path(__file__).resolve().parent
PCB = ROOT.parents[1] / "pcb"
# x, y are in each enclosure's physical (right-handed) frame.
# Parent LED entries are the centers of the PCB-aligned cylindrical pickups.
DESIGNS = {
    "3K": ("rev3k", [(54.04, 7.38), (56.9, 8.12), (61.22, 8.12)], (56.9, 8.35)),
    "3L": ("rev3l-placement", [(50.176199, 6.549078), (53.020803, 7.174744),
                              (57.164219, 7.588558)], (50.77, 7.35)),
    "3M": ("rev3m", [(44.696867, 5.360356), (47.341867, 5.732469),
                     (51.298334, 6.9745)], (45.09, 6.5)),
}
LABELS = ("WIFI", "AUX", "BUS")
PITCH = 9.4


def disc(x, y, z, radius):
    return b.Pos(x, y, z) * b.Circle(radius)


def rod(x, y, low, high, radius):
    return b.extrude(disc(x, y, low, radius), amount=high - low)


def key(x, y, z0, z1, clearance):
    """Buried index tab; the round viewing face stays uninterrupted."""
    return b.Pos(x, y, z0) * b.Box(
        1.85 + clearance, 1.00 + 2 * clearance, z1 - z0,
        align=(b.Align.MIN, b.Align.CENTER, b.Align.MIN))


def guide(source, outlet):
    x, y = source
    u, v = outlet
    # Horizontal sections at the pickup and outlet keep both optical faces flat.
    slope = b.loft([disc(x, y, 11, .88), disc(u, v, 26.5, .88)], ruled=True)
    return (rod(x, y, 6.9, 11, .88) + slope + rod(u, v, 26.5, 30.52, .88)
            + rod(u, v, 27.75, 28.5, 1.40) + key(u, v, 27.8, 29.25, 0))


def save(part, path):
    assert part.is_valid and len(part.solids()) == 1, path
    b.export_step(part, path.with_suffix(".step"))
    b.export_stl(part, path.with_suffix(".stl"), tolerance=.025, angular_tolerance=.20)


def clearance(part, obstacle):
    return round(part.distance_to(obstacle), 4)


def overlap(a, c):
    common = a & c
    return sum(s.volume for s in common.solids()) if common is not None else 0.0


def build(rev):
    folder, sources, (cx, cy) = DESIGNS[rev]
    parent = PCB / folder / "case"
    out = ROOT / rev
    out.mkdir(exist_ok=True)
    outlets = [(cx + i * PITCH, cy) for i in (-1, 0, 1)]
    guides = [guide(a, b_) for a, b_ in zip(sources, outlets)]
    checks = {"pitch_mm": PITCH, "indicators": {}, "lids": {}}
    for i, (name, src, port, part) in enumerate(zip(LABELS, sources, outlets, guides), 4):
        save(part, out / f"D{i}-{name}")
        checks["indicators"][name] = {"ref": f"D{i}", "pickup_xy_mm": src, "window_xy_mm": port}
    parent_checks = json.loads((parent / "case-checks.json").read_text())
    with (parent.parent / "evidence/component-body-edge.csv").open() as stream:
        bodies = {r["ref"]: r for r in csv.DictReader(stream)}
    for entry in checks["indicators"].values():
        body = bodies[entry["ref"]]
        center = [(float(body["left"]) + float(body["right"])) / 2,
                  parent_checks["pcb_mm"][1] - (float(body["top"]) + float(body["bottom"])) / 2]
        assert dist(center, entry["pickup_xy_mm"]) < .001, entry
    # Conservative module bounding box from the case's engineering reference,
    # transformed via the C3 switch datum. Model both module and C3 antenna lead.
    ox, oy = parent_checks["c3_switches_case_xy"]["BOOT"]
    x0, y0 = ox - 79.0, oy + 8.4725
    module = b.Pos(x0 + 77.463, y0 - 21.820, 15.60) * b.Box(
        98.444 - 77.463, 21.820 - 4.015, 6.85, align=(b.Align.MIN,)*3)
    antenna = b.Pos(4.5, -2.95, 8.) * b.Box(40, 1.8, 20, align=(b.Align.MIN,)*3)
    path = parent_checks["c3_coax_points_case_xyz"]
    lead_segments = []
    for a, c in zip(path, path[1:]):
        v = b.Vector(c) - b.Vector(a)
        lead_segments.append(b.Solid.make_cylinder(1, v.length, b.Plane(origin=a, z_dir=v)))
    base = b.import_step(parent / "common-base.step")
    checks["pair_min_gap_mm"] = min(clearance(a, c) for a, c in combinations(guides, 2))
    for name, obstacle in [("base", base), ("module_envelope", module), ("c3_fpc", antenna),
                           ("c3_coax", b.Compound(children=lead_segments))]:
        checks[name + "_min_guide_gap_mm"] = min(clearance(p, obstacle) for p in guides)
    assert all(v > 0 for k, v in checks.items() if k.endswith("gap_mm")), checks
    for chip in ("c3", "c6"):
        lid = b.import_step(parent / f"closed-usb-lid-{chip}.step")
        # Restore the three stock cylindrical openings, only in the fixed roof.
        for x, y in sources:
            before = lid.volume
            lid = lid + rod(x, y, 28.5, 30.5, .99)
            assert abs(lid.volume - before - 2*pi*.99**2) < .0001
        for (x, y), label in zip(outlets, LABELS):
            bore = rod(x, y, 28.49, 30.6, 1.08)
            socket = key(x, y, 28.49, 29.45, .20)
            letters = b.Text(label, font="DejaVu Sans", font_style=b.FontStyle.BOLD,
                             font_size=3.35)
            # Compare the volume removed to a complete cut through solid roof.
            # This detects a legend or aperture that lands on a switch slot.
            engraving = b.Pos(x, y - 3.65, 29.7) * b.extrude(letters, amount=.82)
            before = lid.volume
            lid = lid - engraving
            assert abs(before - lid.volume - letters.area * .8) < .001, label
            lid = lid - (bore + socket)
        pipe_overlap = [round(overlap(lid, p), 6) for p in guides]
        assert max(pipe_overlap) < .0001, (rev, chip, pipe_overlap)
        closure = overlap(lid, base)
        assert abs(closure - parent_checks[chip + "_closure_interference_mm3"]) < .001
        checks["lids"][chip] = {"guide_overlap_mm3": pipe_overlap,
                                "closure_interference_mm3": round(closure, 6)}
        save(lid, out / f"lid-{chip}")
    (out / "geometry.json").write_text(json.dumps(checks, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", choices=DESIGNS)
    build(parser.parse_args().revision)
