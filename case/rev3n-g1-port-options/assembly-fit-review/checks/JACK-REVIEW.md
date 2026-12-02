# RJ45 opening and cable release

The common Rev 3N-G1 base had a real 0.63 mm channel between its outer lip and inner PCB screen at the lower latch shoulders. At the centre of the upper lip, there was also a shallow 0.10 mm recess spanning 0.98 mm between the outer edge and inner return. Both features appeared in native STEP sections and in the printable meshes.

The revised base joins the lower shoulders to the inner screen. The opening flares towards the cable and has 1.05 mm radius corners where its sides meet the sill. Its straight lower throat is 14.96 mm wide. The central back wall screens the board and leaves room for the downward latch. Each of the five lids carries its existing rounded mouth profile through to its inner return. These changes are integral to the base and lid. The plug latches in the jack. The case guides the boot with clearance.

![Cross sections through the cable entrance and a lower shoulder, before and after](jack-sections.svg)

## Native CAD checks

A direct insertion sweep runs from 40 mm outside the board datum to the front of J1. All five base/lid pairs gave the same results. The values include the transition radii at the bottom corners.

| Sweep | Old closest clearance | Revised closest clearance |
| --- | ---: | ---: |
| Existing 15.2 mm wide upper boot-body allowance | 0.500 mm | 0.500 mm |
| Existing 9.4 mm wide lower latch-guard allowance | 0.410 mm | 0.411 mm |
| 14.2 × 15.5 mm full-width bound for MH boot, at the assumed height below | 25.99 mm³ intersection | 0.303 mm clearance |

The MH Connectors boot measures 14.0 mm wide, 15.3 mm tall over the latch guard, and 28 mm long. The supplementary sweep inflates the width and height by 0.10 mm on each side and conservatively carries that full rectangle to the jack face. Locating the uninflated low point at z = 0.70 mm in **case coordinates** is an assumption about the seated plug and guard. The aperture clears that test at nominal CAD dimensions. The rectangular sweep does not reproduce a flexible boot. [MH Connectors boot drawing](https://www.mhconnectors.com/storage/components/mhrj45srb-xx.pdf)

Monoprice identifies a molded PVC boot and a 6.0 ± 0.2 mm cable jacket. Its drawing lacks the maximum boot profile, seated boot location and latch travel. Our original 15.2/9.4 mm gauges are engineering allowances. Use a full-boot Monoprice 2114 or 2288 for the first-print check. [Monoprice cable drawing](https://downloads.monoprice.com/files/specsheets/Cat6_UTP_24AWG_Tech_Drawing_250922.pdf) · [Reference cable](https://www.monoprice.com/product?p_id=2114)

The nominal 15.2 × 18.05 × 11.45 mm J1 body has 0.427 mm minimum clearance during vertical board insertion. The local strip of PCB by the jack has 0.380 mm. Each lid clears the jack by 0.500 mm when lifted vertically. Native section rays across the repaired lower shoulder and upper lip each meet one uninterrupted thickness of plastic. All six STEP files contain one valid solid each, all six STLs are watertight, consistently wound volumes, and the modeled closure detents retain their original 0.279 mm³ interference. [Native check results](jack-screen.json) · [EVERCOM 5301 drawing](https://chinarj45.com/uploads/20260211/99f6f1d1acfb5da691ec9e117bc8ba1c.pdf)

## First print

With the appliance disconnected, seat the board and close the lid. Compare the same cable in the uncased jack and in the enclosure. Both ends should click fully home, resist a light pull, and release with a fingertip pressing the boot guard. Check the release while the unit rests against its intended mounting surface. Reject a print that leaves the latch partly depressed, needs a tool to unplug, or loads the jack sideways. Check for strings or an elephant-foot lip inside the entrance. Physical fit, plug retention, finger access and resistance to liquid ingress remain unqualified.
