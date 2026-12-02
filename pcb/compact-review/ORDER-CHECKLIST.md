# Ordering checklist for the compact boards (3K, 3K-C2, 3L, 3L-E, 3M)

**Historical scope.** This checklist covers the five revisions named above. For 3N-G1 or 3L-C2, start with the [current candidate files and checks](../README.md#current-prototype-candidates). Each board has its own CAM, BOM and placement records.

This is the step-by-step order for the compact carriers at JLCPCB. It complements the [corrective review](../COMPACT-FIX-REGISTER.md), which explains why each check exists. [Rev 2.2 ordering](../ORDERING.md) does not apply to these boards: they are four-layer, use different files and need through-hole assembly.

All five boards are **experimental**. Nothing here replaces the powered bench tests listed in the corrective review. Order a small first article (five boards), not a production batch.

## 1. Pick the board and its files

Upload the three files from the board's own `manufacturing/` folder. Never mix files between boards: the outlines, coordinates and reference sets differ.

| Board | Size | Fitted parts (all top side) | Gerber zip | BOM | CPL |
| --- | --- | ---: | --- | --- | --- |
| [3K-C2](../rev3k-two-local/) (recommended first electrical article) | 70 × 32 mm | 74 | `CAM-3K-C2-review.zip` | `BOM-3K-C2-review.csv` | `CPL-3K-C2-review.csv` |
| [3L-E](../rev3l-efuse-eco/) | 65 × 30 mm | 73 | `CAM-GEA-Adapter-Rev3L-ECO-review.zip` | `BOM-GEA-Adapter-Rev3L-ECO.csv` | `CPL-GEA-Adapter-Rev3L-ECO.csv` |
| [3K](../rev3k/) (baseline) | 70 × 32 mm | 72 | `CAM-GEA-Adapter-Rev3K-review.zip` | `BOM-GEA-Adapter-Rev3K.csv` | `CPL-GEA-Adapter-Rev3K.csv` |
| [3L](../rev3l-placement/) (baseline) | 65 × 30 mm | 72 | `CAM-GEA-Adapter-Rev3L-review.zip` | `BOM-GEA-Adapter-Rev3L.csv` | `CPL-GEA-Adapter-Rev3L.csv` |
| [3M](../rev3m/) (no test points, no J7) | 59.944 × 27.432 mm | 68 | `CAM-GEA-Adapter-Rev3M-review.zip` | `BOM-GEA-Adapter-Rev3M.csv` | `CPL-GEA-Adapter-Rev3M.csv` |

The underside legend names the board (for example **GEA 3K-C2 / PROTO**). Check that the Gerber viewer shows the name you meant to order. This matters most for 3K-C2: the layer files inside its zip are named `GEA-Adapter-Rev3K-*`, the same as plain 3K, so only the zip name, the BOM/CPL names and the legend tell them apart.

The `-review` in the zip names is historical. These zips are the order files: CI regenerates them from the KiCad design in the pinned KiCad 9.0.9 container and checks they match.

## 2. PCB options

| Option | Setting | Why |
| --- | --- | --- |
| Layers | 4 | Two inner copper layers carry the ground planes and part of 5 V |
| Thickness | 1.6 mm | KiCad stackup and the printed case both assume 1.6 mm |
| Outer copper | 1 oz | The power-drop models assume 35 µm outer copper |
| Inner copper | 0.5 oz | Matches the KiCad stackup (15.2 µm). 1 oz inner lowers the modeled drops slightly; it is optional, not required |
| Stackup | JLC's default four-layer stackup | No controlled impedance is needed |
| Surface finish | Lead-free (LF HASL or ENIG) | The documents quote lead-free assembly; ENIG gives flatter lands for the 2 × 2 mm eFuse QFNs |
| Via covering | Tented | The designs rely on board-level tenting; several vias sit within about 0.1 mm of a same-net land |
| Solder mask | Green for the first article | The eFuse pads are 0.2 mm apart. Confirm with JLC that their mask dam survives between them if you choose any other colour. The QR needs a mask darker than the white legend; green qualifies |
| Silkscreen | White | The underside QR is white legend with dark modules formed by the mask |
| Mark on PCB | Remove mark, or specify a location away from the underside QR between the socket rows | A factory order number printed across the QR stops it scanning |
| Edge rails / panel | Let JLC decide, and accept any rail or breakaway tooling they ask for | Each board has fitted bodies inside JLC's 2.5 mm body-to-edge guideline: 15 on 3K and 3K-C2, 18 on 3L and 3L-E and 24 on 3M, where L1 sits 0.24 mm from the edge. J1 overhangs the edge by 0.38 mm by design. Expect rails or tooling on 3M |

## 3. Assembly options

- **Assembly type:** Economic, top side only. All SMT parts are on the top. Nothing is placed on the bottom.
- **Through-hole parts:** J1 (RJ45), J5 and J6 (XIAO sockets) and, on 3K, 3K-C2, 3L and 3L-E, J7 (bus-monitor header). Make sure the quote includes through-hole soldering for all of them. 3M has no J7.
- **Quantity:** assemble all five boards.
- **Stock:** up to nine lines are Extended library parts with feeder fees, including both eFuses (TPS259470ARPWR, C3662799), the buck inductor, the RJ45 jack, the sockets and the SMF17A TVS diodes. Check stock for every line before paying. If the eFuse is out of stock, wait: there is no drop-in substitute in the design.
- **Unmatched or DNP parts:** the BOMs list fitted parts only. If the uploader reports any designator as missing a part, stop and compare it with the BOM before continuing.

## 4. Before you pay: check the placement preview

JLC rotates parts from its own library models, which do not always share KiCad's zero orientation. The CPL files carry KiCad's native rotation. After the BOM and CPL upload, open the placement preview and check each polarized part against this table. If one is wrong, rotate it in the preview, or add a note for JLC's engineer, before paying.

Directions are in the top view with the board as the preview shows it. Here J1 (the RJ45 jack) is at the left edge and the XIAO sockets are at the right. Every polarized part has the same orientation on all five boards.

| Part | What to check | Pin 1 or cathode should be toward |
| --- | --- | --- |
| D4 green LED | Cathode mark | left |
| D5 red LED, D6 yellow LED | Cathode mark | bottom |
| D11 PMEG2010ER (buck output diode) | Cathode band | bottom |
| D18, D20 SMF17A (input TVS) | Cathode band | top |
| D9 BAV99 | Pin 1 | upper left |
| Q1 AO3400A | Pin 1 | upper left |
| U4 74LVC2G07 | Pin 1 dot | lower left |
| U5 74LVC2G07 | Pin 1 dot | upper left |
| U8 AP63205 buck | Pin 1 dot | upper left |
| U9, U10 TPS259470A eFuses | Pin 1 dot | upper left |
| U11 SRV05-4 | Pin 1 dot | lower right |
| J5, J6 XIAO sockets | Body centered on its seven holes, not on one end | both sockets centered on their holes |
| J1 RJ45 | Jack mouth at the left board edge; body centered about 6.6 mm from its pin row toward that edge | left edge (mouth overhangs 0.38 mm) |

The table was generated from each board's KiCad file and CPL. The pin-1 pad positions for each board are in its `.kicad_pcb`. Non-polarized resistors, capacitors and the inductor need no check.

Then confirm in the preview:

1. All parts sit on the top layer. The bottom layer should be empty apart from the QR, the legend and the socket solder joints.
2. The underside legend and QR are not covered by the factory order mark.
3. JLC's DFM report has no copper, drill or mask errors. Reply to any engineer question before production starts.

## 5. After the boards arrive

Do not power the boards from an appliance until the first-article checks in the [corrective review](../COMPACT-FIX-REGISTER.md#first-article-review-order) are complete. Inspect them in this order:

1. Inspect under magnification: eFuse QFN joints (U9, U10), the buck (U8), and the polarity of every part in the table above.
2. Check for shorts with a meter, unpowered: VDC, /ALT_PWR, /V_INPUT, 5 V and 3.3 V each to ground.
3. Use a current-limited bench supply with no XIAO fitted. Bring up one appliance input at a time and check about 5 V at the module socket (J6.7) and the absence of 3.3 V back-drive.
4. Fit the XIAO, flash the matching [firmware profile](../../firmware/shared-rev3c/README.md) over USB with the appliance cable unplugged, then remove USB before connecting the appliance.
