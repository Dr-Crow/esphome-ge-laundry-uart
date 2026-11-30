# Rev 3N-G1 return-path review

The frozen G1 routing used for both solves has SHA-256 `72ac0f9d078320a41cc8224ec32f8ff8deb407a82a6a840d2ffbdc876b302ed6`. KiCad 9.0.9 reported zero DRC rule violations, opens and schematic parity issues. The original Rev 3N control has SHA-256 `8e3b9a4e043446e6ad1a2b15b1e572fd0d9dcf400ecf4912eb25e60f47b80b73`. Both have the same 59.944 × 27.432 mm outline.

The finished Rev 3N-G1 board has SHA-256 `a1bb0570646b908ea9877855ae0d6007b64c9872360b556605383c639171f6bf`. Independent checks matched the copper records and separately plotted manufacturing copper of the routing freeze and the final named board. [CAM identity](merge-cam-identity.json)

## Modeled jack-to-module ground drop

| Mesh | Original 3N | G1 | Reduction | 65 × 30 mm 3L-C2 |
|---|---:|---:|---:|---:|
| 0.125 mm | 20.857 mV | 7.454 mV | 64.3% | 3.453 mV |
| 0.100 mm | 22.836 mV | 7.581 mV | 66.8% | 3.424 mV |

Each column applies 0.60 A between the jack ground, J1 pin 8, and module ground, J6 pin 6. The result is a modeled board-copper voltage difference. Harness, contacts, regulators and semiconductor drops are separate. The 3L-C2 comparison uses the same copper assumptions.

The G1 0.125 mm mesh gives 12.423 mΩ. Its predicted ground drop at 1.01 A is 12.548 mV. That current approximates the eFuse nominal current-limit setting with a 3.3 kΩ resistor. Current-limit tolerance and fast transients still require fault testing. [TI TPS25947 datasheet, equation 7](https://www.ti.com/lit/ds/symlink/tps25947.pdf)

## What changed

The original return concentrated 19.319 of its 34.761 mΩ in the rear copper, with the highest local losses along the southern edge. The reroutes make northern and southern return paths available on the same four-layer stack. Five field-selected 0.60/0.30 mm GND vias join different-potential regions on those layers. A 0.23 mm front GND trace links the isolated C6 bypass capacitor return to the socket ground. The full native design includes the C14 relocation and feed widening.

TP6 retains both 2.000 mm exposed copper lands and the 1.000 mm plated hole. Its inner pads are 1.500 mm, giving a nominal 0.250 mm annulus on both unused inner layers. The additional surrounding ground-copper width is available at the narrow southern return. The original and final Gerber circle flashes, mask sizes and Excellon hit appear in [tp6-finished-artwork.csv](tp6-finished-artwork.csv). Confirm registration and finished annulus with the fabricator. [JLCPCB fabrication capabilities](https://jlcpcb.com/capabilities/pcb-capabilities)

## Local return checks

| Terminal pair | Original 3N | G1 |
|---|---:|---:|
| J1.8 → U8.4 | 1.729 mV | 1.600 mV |
| J1.8 → C9.2 | 1.091 mV | 1.073 mV |
| J1.8 → J7.1 | 13.766 mV | 3.786 mV |
| J6.6 → U5.2 | 3.788 mV | 4.495 mV |
| U9.8 → C31.2 | 5.082 mV | 5.036 mV |
| U10.8 → C32.2 | 3.230 mV | 3.208 mV |
| U8.4 → C9.2 | 1.334 mV | 1.295 mV |
| U8.4 → C16.2 | 1.543 mV | 2.086 mV |
| U8.4 → C17.2 | 2.423 mV | 2.416 mV |
| U9.8 → C20.2 | 5.362 mV | 5.307 mV |
| U10.8 → C21.2 | 3.089 mV | 3.075 mV |
| U8.4 → C10.1 | 1.363 mV | 1.338 mV |
| U8.4 → C30.2 | 1.452 mV | 1.534 mV |
| J6.6 → U11.2 | 21.934 mV | 7.733 mV |
| J6.6 → U4.2 | 2.200 mV | 2.377 mV |

These values use a separate 0.60 A injection for each pair to expose resistance. Logic inputs and small bypass capacitors do not draw that DC current. A DC sheet model does not predict switching-loop inductance, regulator stability, emissions, RF behavior, fault interruption or actual current spikes.

## Reproduction and verification

1. Use the frozen native board, filled zones, and an environment with KiCad 9 pcbnew, NumPy and SciPy. The extraction used pcbnew 9.0.2 with an independent pinned KiCad 9.0.9 native design check and Gerber export.
2. Run `OPENBLAS_NUM_THREADS=1 /usr/bin/python3 models/ground-field.py BOARD.kicad_pcb 0.125 return-0.125mm.csv`, then repeat with `0.100`. The script emits each CSV plus a raw field for the map.
3. Compare [the 0.125 mm returns](return-0.125mm.csv), [the 0.100 mm returns](return-0.100mm.csv) and [the matched maps](ground-return-map.png). The original 3N and 3L-C2 control CSVs include their numerical endpoint results.

The four-layer resistive network samples native GND pours, tracks and pads. For compatibility with the pinned [Rev 3N reference model](https://github.com/Dr-Crow/esphome-ge-laundry-uart/tree/58ef6597df4bb155690c45c914f0ce3f2391cfcd/pcb/rev3n/evidence/power), the model uses 35 µm outer copper, 15.2 µm inner copper, 20 µm barrel plating and layer centers at 0, 0.22, 1.32 and 1.60 mm. It solves an isothermal 20 °C network with resistivity 1.724 × 10⁻⁸ Ω·m. Plated holes are approximated by vertical resistors and contacts are snapped to the nearest sampled copper. Narrow thermal spokes and curved edges exhibit mesh sensitivity. The two resolutions give a sensitivity comparison, not an error bound.

Before order, have the fabricator review the actual four-layer stack, finished copper, hole wall plating, TP6 registration, assembly clearances and tooling. On isolated, current-limited hardware, compare jack-to-module GND drop and local supply at both C3/C6 modules under sustained and transient load, source transfer and simultaneous supply/USB conditions. Verify eFuse and regulator behavior and C6/C14 local waveforms separately. These calculations are engineering review evidence. Manufacturing acceptance and powered measurements remain open.
