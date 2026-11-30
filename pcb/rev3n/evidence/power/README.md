# Rev 3N power and ground review

**Keep the 65 × 30 mm 3L-C2 as the lower-risk first article.** The 59.944 × 27.432 mm Rev 3N preserves the complete circuit and routes both eFuse output bypasses directly on top. Its ground return has more resistance and the C14 branch is weaker. Final 3N is an experimental review candidate. Factory review and powered validation remain open.

| Source | Native PCB SHA-256 |
|---|---|
| 65 × 30 mm Rev 3L-C2 | `465a4a431f86434131f554992dfb1a632a7a45e31480ce5f4911c652bb5828be` |
| Final named Rev 3N | `8e3b9a4e043446e6ad1a2b15b1e572fd0d9dcf400ecf4912eb25e60f47b80b73` |
| Final routed freeze before naming | `d79f36a9328579089de80d038f30a9800d49fd34d2d4c99e2f50f027bf5d7330` |
| Final-matched control before D11 widening and U4 return | `28a3f4ce44dc9687dd57de9bf7b4ff5874cbf8eb87e0d0e8eb61f25465651ee4` |

The named board’s extracted rail and ground lands, tracks, plated vias and serialized native ground fills on all four layers match the freeze used for the refined mesh. [Geometry identity](geometry-identity.json)

## Modeled copper voltage drop

Values are mV at 0.60 A applied to each terminal pair separately, at room temperature. The three columns use 35 µm outer copper. “Half” models 15.2 µm inner copper, and “one” models 30.48 µm inner copper. The regulator changes current between input and output. The 100 nF C14 itself does not draw 0.60 A DC. Its row exposes the length and width of its supply connection.

| Route | 3L-C2 half | 3N half | 3N one |
|---|---:|---:|---:|
| Primary appliance input, J1.1 → U9.5 | 8.545 | 8.634 | 8.634 |
| Alternate appliance input, J1.3 → U10.5 | 19.562 | 13.151 | 8.341 |
| Primary protected output to buck, U9.6 → U8.3 | 15.744 | 26.123 | 26.123 |
| Alternate protected output to buck, U10.6 → U8.3 | 12.349 | 27.644 | 27.644 |
| Inductor to D11, L1.2 → D11.2 | 2.520 | 1.593 | 1.593 |
| D11 cathode to JP3, D11.1 → JP3.1 | 2.166 | 12.361 | 6.517 |
| JP3 to XIAO 5 V, JP3.2 → J6.7 | 30.709 | 26.401 | 13.166 |
| Module 3.3 V to U5, J6.5 → U5.5 | 28.195 | 12.317 | 7.786 |
| Module 3.3 V to C14, J6.5 → C14.2 | 33.566 | 106.851 | 62.035 |
| Jack ground to module ground, J1.8 → J6.6 | 3.453 | 20.857 | 18.581 |

The sum of the inductor-to-module 5 V feed and jack-to-module GND return is **61.21 mV on 3N**, versus **38.85 mV on 3L-C2** at 0.60 A. At 1.01 A the 3N sum is 103.04 mV and 104.07 mW. These are endpoint sensitivities. Diode, jumper, socket, source and harness drops are additional. R34/R41 set a nominal limit of approximately 1.01 A. That value does not bound all possible transient current. [3N rail results](final-3N/rails.csv) · [Baseline rail results](baseline-3LC2/rails.csv)

## Matched changes

- Widening parts of the In2 diode-cathode run reduced modeled D11-to-JP3 drop from 16.719 to 12.361 mV at 0.60 A, a 4.358 mV improvement. Two-dimensional sheet geometry includes taper spreading and the front trace plus via barrel. The endpoint-track model overcredits closely overlapping short segments at the taper. Use the adjusted rail table and sheet results for D11. [Final sheet](final-3N/D11-sheet.csv) · [Control sheet](matched-control/D11-sheet.csv)
- The direct U4 ground return lowered J6.6-to-U4.2 drop from 3.116 to 2.200 mV. The matched jack-to-module drop changed from 20.840 to 20.857 mV. Both are 0.125 mm mesh results with half-ounce inner copper. The combined change improves the measured power branches with a small whole-board return difference under these assumptions. [Final return mesh](final-3N/ground-0.125mm.csv) · [Control return mesh](matched-control/ground-0.125mm.csv)
- U9/C31 and U10/C32 positive branches stay on F.Cu, at 2.934 and 2.695 mm respectively. C31/C32 ground land to local via is 1.344/1.410 mm. The U10 capacitor-via to eFuse-via separation extracted from the native PCB is 5.915 mm. C21-to-U10 input bypass is 7.276 mm on top, compared with 15.388 mm and three transitions on the original 3L-C2. [Local bypasses](final-3N/bypass.csv) · [Sensitive routes](final-3N/sensitive-routes.csv)

## Checks that determine the ordering decision

1. On an isolated low-voltage fixture, measure ground difference from J1 to J6 under the actual radio bursts and power-source states. Check 5 V and 3.3 V at module pins and local U4/U5/U11 supplies with short ground connections. Record enclosed temperatures at the buck, eFuses, D11 and module. The 0.25 mm mesh fails to resolve the narrow global return on 3N. The 0.125 mm mesh connects it. Fine geometry still limits quantitative confidence.
2. Measure both eFuse IN, OUT and local GND during startup, priority handoff, hot-plug and fault interruption. Confirm the installed bypass capacitors under DC bias. Verify signal steering and reverse currents for the supported USB and appliance states using isolated equipment. The shared ground does not provide galvanic isolation. Simultaneous appliance/USB use remains unqualified.
3. Confirm finished outer/inner metal thickness, etched width and via plating for the exact factory stack. JLC publishes ±20% width tolerance and a representative 15.2 µm finished half-ounce inner layer. If every trace width were 80% of design and copper uniformly 85 °C, holding contact geometry and metal thickness constant, a factor of approximately 1.57 bounds the idealized rail-network resistance change. This does not cover a lost neck or validate ground-plane resistance.

## Model and sources

The rail solve uses actual track centerlines, widths and layer contacts with parallel routes. Overlapping conductors are idealized contacts except in the D11 sheet model. The ground solve samples all four filled GND layers, ground pads, tracks and barrels on a square grid. Its snap allowance is 0.85 mm for vias and through-holes. It can bridge a tiny clearance or miss a thin spoke. The local branch lengths use explicit copper endpoints and adjacent vias. Width bins and adjacent-plane projections are geometric records. The model assumes 1.724 × 10⁻⁸ Ω·m copper, 20 µm via-wall plating and layer centers 0 / 0.22 / 1.32 / 1.60 mm. Barrel resistance through the jump link and solder joint is outside the modeled terminals. DC loss does not establish transient stability, RF behavior, maximum temperature or current rating. Native pinned signoff used KiCad CLI 9.0.9; the geometry interface used pcbnew 9.0.2. The pinned 3L-C2 rail and 0.25 mm ground reports were reproduced before comparison.

[Pinned 3L-C2 design and evidence](https://github.com/Dr-Crow/esphome-ge-laundry-uart/tree/b29b37e8b4eea875f11dc9821cd5dbee9cca3139/pcb/rev3l-two-local) · [Reference DC methods](https://github.com/Dr-Crow/esphome-ge-laundry-uart/tree/b29b37e8b4eea875f11dc9821cd5dbee9cca3139/pcb/rev3k/evidence/power) · [TI TPS25947 layout and fault guidance](https://www.ti.com/lit/ds/symlink/tps25947.pdf) · [JLC laminate thickness](https://jlcpcb.com/help/article/multi-layer-pcb-standard-laminated-structures) · [JLC fabrication tolerances](https://jlcpcb.com/capabilities/pcb-capabilities)
