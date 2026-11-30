# Rev 3L-C2 compact diagnostic prototype

**65 × 30 × 1.6 mm.** Rev 3L-C2 fits the complete 3K-C2 circuit on the original 3L outline. The PCB is 12.95% smaller by area than 3K-C2. Both protected appliance inputs, priority switching, C9 at the buck input, both local eFuse output capacitors, the GEA interfaces, J7, all selectors, 18 test points and the C3/C6 sockets are present. Inspect this candidate if compact size matters. Keep the 70 × 32 mm 3K-C2 as the first-article fallback. Factory acceptance, enclosed thermal testing and powered first-article validation remain open.

[KiCad project](design/GEA-Adapter-Rev3L-C2.kicad_pro) · [Schematic PDF](evidence/schematic.pdf) · [Top CAM](evidence/CAM-top.png) · [Underside CAM](evidence/CAM-bottom.png) · [Review CAM ZIP, BOM and CPL](manufacturing/) · [Larger 3K-C2](../rev3k-two-local/README.md)

## What changed

The 3K-C2 schematic and this schematic have the same 232 native net/pin memberships. The physical boards match on all 236 footprint/pad/net records, and the fitted BOMs are byte-identical. Each board has 74 fitted top-side parts and 32 distinct order codes. Compared with original 3L, only R18 and R33 moved. C31 and C32 were added. The other 96 footprint locations and orientations, including both module sockets, all switches/links, connectors, test points, LEDs and mount holes, match 3L. The RF keepout and socket pour relief also match. [Layout measurements](evidence/layout-change.json) · [Pad and via audit](evidence/geometry.json)

Both eFuse output branches run on front copper. The primary branch passes a via serving the rest of the rail but stays on the front layer all the way to C31. The secondary branch terminates 0.139 mm off the C32 land center, within the land. R33 stays near U9 and its local ground. BOOT, the fault/divider wiring and nearby GEA signals were routed around the bypass paths. Three 3.3 V segments were widened. Five ground stitches improve the return through the connected pours. A redundant signal via overlapping the J6.1 socket land was removed and the trace uses the existing plated socket hole.

| Local bypass measurement | U9 to C31 | U10 to C32 |
| --- | ---: | ---: |
| OUT land to positive land, closest edges | 1.406 mm | 1.089 mm |
| Front track centerline, from its endpoint on OUT to its endpoint on the capacitor | 2.934 mm | 2.695 mm |
| Layer transitions in the positive branch | 0 | 0 |
| Capacitor ground center to return via, along copper | 1.344 mm | 1.410 mm |
| Capacitor ground via to eFuse ground via, center to center | 5.126 mm | 5.885 mm |

Both use Samsung CL31A106KBHNNNE, 10 µF 50 V X5R, the same C13585 part as C9. Samsung’s typical room-temperature curve gives 2.55 µF at 15 V and about 1.79 µF at 19.67 V per part. TI calls for local ceramic OUT capacitance and recommends more than 1 µF for transient suppression. Temperature, aging, DC bias and part variation matter. The capacitance and loop geometry justify a first-article test. Measure the local waveforms. [Samsung characteristics](https://product.samsungsem.com/mlcc/CL31A106KBHNNN.do) · [TI TPS25947 datasheet](https://www.ti.com/lit/ds/symlink/tps25947.pdf)

## Power and thermal comparison

The native stack and DC model use 35 µm outer copper, 15.2 µm inner copper on both layers and a 1.6 mm board. The model assumes 20 µm via-wall plating. JLC uses 15.2 µm in its four-layer half-ounce calculator. Its reference dimensions are typical. Obtain the actual build's finished copper, minimum etched width and barrel plating at factory review. The same conductance graph and 0.25 mm ground mesh were used for both layouts. Each row applies 0.60 A independently. The converter changes current between its input and output, and the 3.3 V branches carry different loads in use. [JLC stackup guide](https://jlcpcb.com/help/article/user-guide-to-the-jlcpcb-impedance-calculator) · [Model and assumptions](../rev3k/evidence/power/README.md) · [Rail results at 0.60 and 1.01 A](evidence/rail-paths.csv) · [Return results](evidence/ground-return.csv)

| Copper voltage drop at 0.60 A | 3K-C2 | 3L-C2 |
| --- | ---: | ---: |
| Primary input, J1.1 to U9 IN | 10.875 mV | 8.545 mV |
| Alternate input, J1.3 to U10 IN | 24.606 mV | 19.562 mV |
| U9 OUT to buck input | 17.183 mV | 15.744 mV |
| U10 OUT to buck input | 13.443 mV | 12.349 mV |
| Module 5 V, JP3.2 to J6.7 | 32.325 mV | 30.709 mV |
| Module 3.3 V to U5 / C14, each branch screened separately | 34.192 / 34.592 mV | 28.195 / 33.566 mV |
| Ground, J1.8 to J6.6 | 3.405 mV | 3.444 mV |

The 3L-C2 ground result before the five added stitches was 4.149 mV. At 30.48 µm inner copper, the final compact ground drop is 1.918 mV. The compact board has 200 through-vias including 43 on ground, compared with 193 and 39 for 3K-C2. Both eFuse OUT branches have their own ground via. The extended module 5 V conductors include 31.9 mm of 0.90 mm In2 copper across the net. Short 0.26 mm inner segments remain on power nets, including alternate input. Inspect these and the sockets under load.

With 3.3 kΩ ILIM resistors, 1.01 A is a **nominal current-limit sensitivity case**. The compact JP3-to-module 5 V feed and the modeled J1-to-module ground path together total 56.92 mΩ. If both carry 1.01 A, their copper dissipates about 58 mW at 20 °C. At an assumed uniform copper temperature of 85 °C, a 0.00393/°C coefficient gives about 73 mW and 72 mV of drop. That calculation gives resistance at an assumed temperature. It cannot predict the hottest trace or the eFuse junction temperature. As a local bound, one millimeter of 0.26 mm × 15.2 µm inner track carrying the full 1.01 A dissipates roughly 4.4 mW at 20 °C. Connector/contact loss, switch loss during faults, source impedance and the closed case need independent measurements. The half-ounce stack is the intended prototype configuration.

## Probe access, case and assembly

All 18 probe lands have a copper flash and solder-mask opening in the delivered CAM on their specified face. Sixteen are accessible from above. **TP14 (secondary overvoltage) and TP18 (secondary fault) require underside access.** For rail bring-up, use TP12 with TP16 at the buck and TP1/TP2 with TP7 at the module. TP3 is the protected input. J7 remains available for isolated listen-only debugging. [Probe map](evidence/debug-pad-map.csv) · [Clearance for both modules](evidence/probe-access.csv) · [Fixture source and STL](fixture/)

Remove the enclosure, seat the board on the 7 mm insulating supports and use two nylon M2.5 fasteners with head diameters up to 5.4 mm. Hold the open frame on edge to reach the underside. Keep the RJ45 breakout cable outside the board perimeter and the J7 lead vertical. The screen uses registered C3 and C6 module outlines, a 4 × 11.6 mm J7 plug, nominal connector bodies, fastener posts and head envelopes, and an extra 0.35 mm around underside solder lands. A straight 2 mm probe shaft clears all 18 positions with either module. The smallest radial allowance is 0.343 mm at TP10 beside R23. Underside clearances are 4.474 mm at TP14 and 3.349 mm at TP18. Check with the actual connector tails, cable boots, tip, module, nuts and printed frame before relying on the fixture. These are individual approach tests.

The 3L case remains **72.2 × 38 × 31.9 mm externally**. The changed component envelopes, expanded by 0.20 mm per side and swept 2.25 mm above the PCB, have zero common volume with the base, C3/C6 lids and light guides in both the original and rounded 3L STEP sets. The smallest separation across those four bodies and case solids is 5.25 mm. The much tighter inherited C3 antenna tolerances still govern the real fit (0.12 mm nominal to lid and 0.35 mm to base). The C6 ceramic has 9.45 mm nominal clearance to the lid in the parent case model. Print-fit the antenna lead, buttons, latch, USB plug and RJ45 cable/boot and assess RF with the lid closed. [Case collision results and source commits](evidence/enclosure.json) · [Case dimensions and antenna checks](../rev3l-placement/case/case-checks.json)

Eighteen fitted bodies lie within JLC's 2.5 mm edge guideline, compared with 15 on 3K-C2. J1 extends 0.38 mm past the edge by design. C6 and R32 are 0.36 and 0.44 mm inside. The package checks include body outlines and connector manufacturer datums. There are 26 through-hole solder joints per board across J1, J5, J6 and J7. The rear paste layer is empty. Ask JLC to check production overlays, connector orientation, nozzle approach, edge rails, wave/selective solder access, mask registration and separation from the jack before quoting any tooling. No via bore or annulus overlaps a surface land, including same-net pads. The tightest annulus clearance is 0.094 mm at R17.1. Keep the factory mark off and scan the QR on a physical sample. The underside CAM preview decoded to the project repository. No cost reduction or quoted price is claimed for 3L-C2. [Body-to-edge distances](evidence/component-body-edge.csv) · [Via clearance](evidence/closest-vias.csv) · [JLC assembly terms](https://jlcpcb.com/help/article/terms-and-conditions-of-jlcpcb-assembly-service)

## Verification and first article

KiCad CLI 9.0.9 passed ERC, all-severity DRC with all track errors enabled, schematic parity and the intended netclass audit. The editing API was pcbnew 9.0.2. Native manufacturing regeneration matched all 13 Gerber/drill files. Independent parsing found four copper layers, 233 plated hits, four nonplated hits and 182 front paste objects. The outline vectors and all four nonplated holes match 3L. All 74 CPL centers are within 0.10 mm of their reviewed body centers. The four connector offsets are source-bound. Use repository CI stages `hardware`, `manufacturing` and `rules` with `--revision rev3l-two-local` to reproduce these checks. [ERC](evidence/ERC.json) · [DRC and parity](evidence/DRC.json) · [Netclasses](evidence/intended-rule-audit.json) · [Manufacturing verification](evidence/manufacturing-validation.json) · [CAM audit](evidence/cam-comparison.json)

1. Get the factory stackup and placement/tooling review. Dry-fit the frame, fully populated board, module variants and case with real cables. Verify the physical QR, test points and solder access.
2. On a current-limited, isolated fixture, measure startup and restart at each source extreme, priority handoff in both directions and controlled fault interruption. Scope each eFuse OUT at its own ground using a short ground spring. TI’s −0.8 V absolute limit is restricted to pulses shorter than 1 µs. Establish operating margin for both undershoot and overshoot.
3. Check inrush with all output capacitors installed. Record input, buck and module rails, ground drop, radio-burst resets and temperatures at the eFuses, buck, alternate-input route and socket feed through thermal soak in the closed case. Test UART levels and edge timing with representative harness capacitance.
4. Disconnect the appliance cable before host USB use. The shared ground and U11 steering path can feed the module through signal pins even with JP3 open. Verify sequencing and reverse current on the isolated fixture. Simultaneous host USB and appliance use remains unsupported.

The compact board is ready for engineering and factory review. First-article measurements decide whether it can replace 3K-C2.
