# Order-readiness review of the compact boards, 2026-11-28 (Claude)

This review covers Rev 3K, 3L and 3M and their two electrical variants, 3K-C2 and 3L-E. It starts from `design/rev3m-firstbuild-size-study` at 850ff37, which contains all five boards. The question was whether the files can be ordered and are likely to work on the first build. Checks used the pinned `kicad/kicad:9.0.9@sha256:e638b79b…a37729` container unless marked otherwise. The fixes are on `review/rev3klm-2026-11-28`.

**Verdict:** the design files and factory packages are consistent and DRC-clean, and nothing found would stop a first article from being built. One step must be done by hand at JLC before paying: check part orientation in the placement preview against the [ordering checklist](../../pcb/compact-review/ORDER-CHECKLIST.md#4-before-you-pay-check-the-placement-preview). The powered bench gates in the [corrective review](../../pcb/COMPACT-FIX-REGISTER.md) are all still open. None of these boards has been built, powered or connected to an appliance.

## What was verified independently

| Check | Result |
| --- | --- |
| ERC, all severities | 0 on all five boards |
| DRC, all severities, all track errors, schematic parity | 0 violations, 0 unconnected, 0 parity issues on all five |
| CAM vs a fresh native export | All 14 members identical on every board after removing version and date lines |
| Netlist vs Rev 3J, pin by pin | 3K and 3L identical. 3K-C2 adds only C31/C32 (V_INPUT to GND) and 3L-E only C31. 3M removes TP1–TP18, J7, R48–R50, JP1, JP2, C30 and D8; J5.4 (D3) now goes straight to GEA2_TX, J5.7 (D6) to GEA3_RX and J5.5 (D4) is unused. These are the JP1/JP2 default positions, and BOOT keeps J6.3 and R2. |
| BOM vs CPL | Same references, all top side: 72 / 74 / 72 / 73 / 68 |
| CPL centers | Every part at the center of its pads, except J1, which uses the reviewed manufacturer body center 6.6 mm toward the edge (same convention as Rev 3C–3J) |
| XIAO socket orientation | J6.7 (5 V), J6.6 (GND) and J6.5 (3.3 V) are at the USB end with J5.1 (D0), matching the XIAO pinout |
| LCSC codes | All 32 distinct codes match the BOM value and footprint package. Stock was not visible and is unverified. |
| Buck layout | C9 sits 1.8–2.3 mm from U8 VIN, the same as Rev 3J. The switch and bootstrap loops are unchanged in length. |
| Firmware | The GPIO table in the compact firmware guide matches the four YAML profiles, and the 3M fixed routes are the profile defaults |
| Repository CI (unit tests, inventory, hardware, manufacturing, rules) | Passes for all five after the fixes below |

## Findings and what was done

| # | Severity | Finding | Action |
| --- | --- | --- | --- |
| 1 | error | None of the five boards was in `ci/manifest.json`, so CI inventory failed for every compact board | Registered all five with Rev 3J's policies and a centroid policy requiring every connector datum |
| 2 | error | The committed Gerber zips for 3I–3M were exported with an unpinned KiCad 9.0.9.1 build. CI rejected the job files. | Re-exported with each board's `generate.py` in the pinned container. Artwork is unchanged; the BOM, CPL and datum files reproduced byte for byte. |
| 3 | error | Each compact board's `placement-origin-review.json` hashed seven Rev 3E model files instead of its own 22-file design. CI could not bind the connector-center review to the current design. | Recorded the current design-input hashes |
| 3b | error | The J5/J6/J7 placement datums used a datum type the CI check rejects, with no manufacturer record behind it | Restated as the existing pad-bounds type. Each `generate.py` reads it. The pad-bounds centre equals the reviewed body centre within 0.001 mm, so every CPL is unchanged. |
| 4 | error | The passive-catalog unit test listed boards only up to Rev 3H | Extended it to all supplier BOMs (36 passive codes) |
| 5 | risk | No ordering guide existed for the compact boards. `pcb/ORDERING.md` is for the two-layer Rev 2.2, and the root README pointed compact owners at the Rev 3C guide. | Added `pcb/compact-review/ORDER-CHECKLIST.md`: files per board, PCB and assembly options, a pin-1 and polarity table for JLC's preview, and first power-up steps. Linked it from the root README, the PCB index, `ORDERING.md` and each board README. |
| 6 | risk | The CPL carries KiCad's native rotations. JLC's library models do not always share KiCad's zero orientation, and no evidence shows any compact CPL checked in JLC's preview. | The checklist gives the expected pin-1 or cathode direction for all 17 polarized parts. The direction is the same on all five boards. |
| 7 | risk | 3M has 24 bodies inside JLC's 2.5 mm edge guideline, including L1 at 0.24 mm and the J5 socket at 0.62 mm. The README gave only the count. | Worst cases listed in the 3L and 3M READMEs and the checklist. Expect edge rails or tooling on 3M. |
| 8 | doc | `pcb/README.md` stopped at Rev 3H and called the set "all seven revisions" | Added rows for 3I, 3J, 3K, 3K-C2, 3L, 3L-E and 3M; scoped the "seven" sentence |
| 9 | doc | The 3M README gave 0.2250 mm as the minimum via-to-land gap. The evidence gives 0.215 mm (R13.2, R38.2) drill-to-land and 0.105 mm annulus-to-land. | Corrected |
| 10 | doc | The fix register linked 3K-C2 and 3L-E through commits that exist only on side branches | Relative links |
| 11 | doc | The firmware guide and GEA3 harness note named only 3K/3L/3M. 3K-C2 and 3L-E owners matched no row. | Both variants named alongside their parents |
| 12 | doc | 3K-C2 bench text could be read as allowing USB and appliance together | Reworded: on the isolated fixture only, never on a live appliance |
| 13 | doc | 3K-C2's zip layer files are named `GEA-Adapter-Rev3K-*`, the same as 3K | Warning in the checklist; files not renamed, because CI binds them to the native project name |

## Checked and left alone

- **SMF17A (D18, D20), 17 V standoff.** The appliance inputs are 12–15 V, and U9/U10 lock out near 18.85 V. The standoff sits above the working range and below the lockout. This is the Rev 3D–3J choice, unchanged.
- **Narrow power copper.** Some VDC, /ALT_PWR, +5 V and +3.3 V segments are 0.2–0.26 mm wide. Most are pad necks or run in parallel with wide copper; the modeled rail drops in each README stay under 35 mV at 0.6 A. Real module load is well below that.
- **Underside QR.** It is inverted (white field, 0.31 mm dark modules formed by mask). The artwork decodes, but print spread and phone support for inverted codes are untested. It is not functional.
- **Design-rule settings.** Mask expansion, minimum mask web and silk clearance are zero in the `.kicad_pro`, so DRC does not check mask slivers between the 0.2 mm-spaced eFuse pads. JLC's DFM is the check (see the checklist's mask row). This is unchanged from Rev 3E–3H.

## Still open before the first article is accepted

1. JLC placement-preview orientation, stock for all lines and the tooling and edge-rail decision (checklist sections 3–4).
2. Every powered and physical gate in the corrective review: input startup and priority, eFuse transients, USB backfeed, GEA2/GEA3 levels on the real harness, C3/C6 RF and the printed-case fit.
3. Which board to build first. The corrective review recommends 3K-C2. 3M has the least probe access and the tightest edges.
