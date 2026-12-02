# Rev 3N-G1 compact prototype

3N-G1 fits the FirstBuild outline of **59.944 × 27.432 mm**. It retains both protected appliance inputs, both local eFuse output capacitors, the power and signal selectors, J7, all 18 probe lands, both socketed XIAO options and the single-sided assembly BOM. This is the candidate for an instrumented **compact first article** once the factory confirms handling and component placement. Rev 3L-C2 remains the lower-impedance alternative with shorter local buffer bypass loops.

[Download the complete engineering review](Rev3N-G1-engineering-review.zip) · [Native KiCad project](design/GEA-Adapter-Rev3N-G1.kicad_pro) · [Manufacturing inputs](manufacturing/) · [Private Board Atlas](https://ge-appliance-board-atlas.foamy-betta-0093.chatgpt.site/ground-return/)

[Independent electrical and factory audit](evidence/final-design-review/PCB-REVIEW.md) · [Readable schematic PDF](evidence/final-design-review/3N-G1-schematic-review.pdf) · [Schematic presentation corrections and parity results](evidence/final-design-review/SCHEMATIC-REVIEW.md) · [Editable schematic review with native evidence](evidence/final-design-review/3N-G1-schematic-review.zip)

## Five-board quote

JLCPCB quoted **$77.74 USD** before shipping and tax for five assembled 3N-G1 carriers with 0.5 oz inner copper. The corrected JLC preview includes every fitted part, the outward-facing J1 jack and vertical J7 header. The comparable 3L-C2 quote was also $77.74. Use the vendor-specific placement file in the quote bundle for JLC review. The engineering ZIP preserves the native body-centered placement file. [Quote and exact inputs](manufacturing/JLCPCB-QUOTE.md) · [Download the JLC quote bundle](manufacturing/Rev3N-G1-JLC-quote-files.zip)

## What the copper change buys

| Modeled at 0.60 A | Rev 3L-C2 | Original 3N | 3N-G1 |
|---|---:|---:|---:|
| Jack ground to module ground, 0.125 mm mesh | 3.45 mV | 20.86 mV | 7.45 mV |
| Same endpoints, finer 0.100 mm mesh | 3.42 mV | 22.84 mV | 7.58 mV |
| Inductor-to-module 5 V copper plus jack-to-module return, 0.125 mm | 38.85 mV | 61.21 mV | 43.89 mV |
| U4 closest routed 100 nF bypass loop | 13.22 mm | 36.65 mm | 36.48 mm |
| U5 closest routed 100 nF bypass loop | 19.93 mm | 32.00 mm | 26.60 mm |

Two signal routes and part of a 5 V branch move around the ground bottlenecks. Five extra ground stitching vias join available plane copper. A short explicit front trace grounds the C6 island. TP6 keeps its 2.0 mm exposed faces and 1.0 mm bore. Its 1.5 mm internal lands leave a 0.25 mm nominal annulus and free copper for ground. C14 moves closer to the module. Widening selected 5 V and protected-input segments reduces the modeled U9/U10-to-buck drops from 26.12/27.64 mV to 22.08/22.92 mV. All 74 fitted parts and 32 distinct supplier codes match the parent BOM. Only C14 changes in the placement file.

The ground reroute reduces the matched 0.125 mm ground drop by **64.3%**. The series copper sum at 0.60 A is within **5.04 mV** of 3L-C2. It sums 1.593 mV from L1 to D11, 12.361 mV from the diode cathode to JP3, 22.477 mV from JP3 to the module, and 7.454 mV for the return. Semiconductor, sockets, jumper and harness contribute additional drops. This screening load differs from the roughly 1.01 A nominal eFuse limit. The model assumes 15.2 µm inner and 35 µm outer copper and 20 µm via plating. It gives DC conduction estimates, with no measurement of temperatures, transients, noise or loaded pin voltage. [Ground evidence](evidence/ground/) · [Rail evidence](evidence/feeds/) · [Local bypass comparison](evidence/logic/)

## Checks and remaining decisions

- **Native and CAM.** KiCad 9.0.9 reports zero ERC violations, zero DRC violations, zero unconnected items and zero schematic-parity differences. The four copper layers and drills were independently replotted and checked. The RF keepout is clear on every layer. All assembly placements and stencil openings are on the front. The reverse QR decodes from the final artwork. [Native reports](evidence/native-validation.json) · [Manufacturing and case review](evidence/physical-and-CAM-review.md)
- **Debug and enclosure.** Sixteen test lands are top-accessible with the board out of its case. TP14 and TP18 need underside fixture access. Both C3 and C6 were checked with a 2 mm probe shaft. The USB-C, RJ45, module, LED and lid datums still match the five 3N case options. Check real probes, cable boots, latch release, button motion, optical brightness and antenna behavior on the first print. [Probe map](manufacturing/probe-fixture-rescreen.csv) · [Case fit](manufacturing/case-compatibility.json) · [Current 3N-G1 case files](../../case/rev3n-g1-port-options/assembly-fit-review/README.md) · [Assembly sequence](../../case/ASSEMBLY-3N-G1.md)
- **Factory.** Request production-file confirmation of all 74 placements, particularly J1 and J7 orientation and hole registration, and both socket rows. Seventeen bodies are within 2.5 mm of an edge and J1 overhangs by 0.38 mm. Confirm handling, any tooling fee, through-hole work and finished copper. Pricing and factory acceptance are separate.
- **Signals.** The JP4-B route grows from 48.16 to 77.54 mm and the pulled-up U4.6 route from 54.24 to 75.48 mm. Each gains three vias. Measure rising edges, ringing and input levels under representative harness loads. U4 at 5 V needs a guaranteed high of 3.5 V. A 3.3 V appliance output may fall short. Both 3N-G1 and 3L-C2 share this receiver. [Logic thresholds](../rev3n/evidence/rev3n-final-logic-review.md)
- **Isolated first article.** Start with an isolated current-limited interface simulator. Verify both local eFuse OUT startup, source handoff and fault waveforms, rail minima during radio bursts, and enclosed thermal behavior. Check USB-only and appliance-only separately on C3 and C6. The board shares ground with the appliance. Disconnect the appliance before connecting a PC or earth-referenced debug gear. Confirm isolation/backfeed behavior on the simulator before any combined-source evaluation.

The normalized PCB SHA-256 is `a1bb0570646b908ea9877855ae0d6007b64c9872360b556605383c639171f6bf`. The [identity record](evidence/native-identity.json) connects the named project to the modeled copper. The original 3N and 3L-C2 files remain available on this review branch. The native package supports opening the project with the standard KiCad 9 libraries installed.
