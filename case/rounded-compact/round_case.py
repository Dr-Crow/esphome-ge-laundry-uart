"""Run with build123d 0.10 and the unzipped indicator-row review as input."""
from pathlib import Path
import argparse
from itertools import combinations
import json
import math

import build123d as b

ROOT = Path(__file__).resolve().parent
RADIUS = 3.0
EDGE_ROLL = 0.85


def volume(shape):
    return 0 if shape is None else sum(s.volume for s in shape.solids())


def rounded(stock, low, high, is_lid):
    bb = stock.bounding_box()
    width, depth = bb.size.X, bb.size.Y
    cx, cy = bb.center().X, bb.center().Y
    profile = b.Pos(cx, cy, low) * b.RectangleRounded(width, depth, RADIUS)
    limit = b.extrude(profile, amount=high-low)
    rim = limit.faces().sort_by(b.Axis.Z)[-1 if is_lid else 0]
    limit = b.fillet(rim.edges(), EDGE_ROLL)
    result = (stock & limit).solids()
    assert len(result) == 1 and result[0].is_valid
    result = result[0]
    bb2 = result.bounding_box()
    assert max(abs(getattr(bb.size, a)-getattr(bb2.size,a)) for a in "XYZ") < .001
    return result


def save(part, path):
    b.export_step(part, path.with_suffix('.step'))
    b.export_stl(part, path.with_suffix('.stl'), tolerance=.025, angular_tolerance=.20)


def build(source, rev):
    src = source / rev
    out = ROOT / rev
    out.mkdir(exist_ok=True)
    base_in = b.import_step(src/'common-base.step')
    base = rounded(base_in, -1.4, 9.1, False)
    save(base, out/'common-base')
    guides = [b.import_step(p) for p in sorted(src.glob('D*.step'))]
    facts = {'corner_radius_mm': RADIUS, 'top_and_bottom_edge_roll_mm': EDGE_ROLL,
             'nominal_diagonal_wall_at_inner_square_corner_mm':
                 round(RADIUS-math.sqrt(2)*(RADIUS-1.8),3), 'lids': {}}
    for chip in ('c3','c6'):
        lid_in = b.import_step(src/f'lid-{chip}.step')
        lid = rounded(lid_in, 0, 30.5, True)
        before = volume(base_in & lid_in)
        after = volume(base & lid)
        overlap = [round(volume(lid & guide), 6) for guide in guides]
        assert abs(before-after) < .001 and max(overlap) == 0
        save(lid, out/f'lid-{chip}')
        facts['lids'][chip] = {'latch_overlap_mm3':round(after,5),
                              'guide_overlap_mm3':overlap,
                              'lid_stock_removed_mm3':round(lid_in.volume-lid.volume,2)}
    (out/'checks.json').write_text(json.dumps(facts,indent=2)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    parser.add_argument('revision',choices=('3K','3L','3M'))
    args = parser.parse_args()
    build(args.input,args.revision)
