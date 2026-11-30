# Rev 3N compact full-service prototype

Rev 3N fits the FirstBuild board outline, **59.944 × 27.432 mm**, with the [65 × 30 mm 3L-C2](../rev3l-two-local/) circuit. Both protected appliance inputs have local eFuse output capacitors. J7, the signal selectors, all 18 probe lands and support for socketed XIAO ESP32-C3 and ESP32-C6 are present. All 74 fitted parts are on the top. TP14 and TP18 are probed from the underside with the board out of its case.

**First-article choice: 3L-C2.** Rev 3N is a fully routed engineering alternative. On a matched 0.125 mm copper mesh, the modeled jack-to-module ground drop at 0.60 A is 20.86 mV on 3N versus 3.45 mV on 3L-C2. The compact board also has longer local bypass loops at U4 and U5. The two eFuse output-capacitor runs retain the reference board’s short top-side paths. The C21 input bypass now reaches its eFuse on front copper in 7.28 mm with no series vias. These are geometry and DC comparisons with assumptions of 15.2 µm finished inner copper and 35 µm outer copper. Actual startup, source handoff, logic thresholds, RF behavior and temperature in the case need first-article measurements.

## Review files

[Download the complete Rev 3N engineering review](Rev3N-engineering-review.zip), including the standalone native project, BOM, CPL, CAM and validation reports.

- Open [the native KiCad project](design/GEA-Adapter-Rev3N.kicad_pro). The PCB SHA-256 is `8e3b9a4e043446e6ad1a2b15b1e572fd0d9dcf400ecf4912eb25e60f47b80b73`. The project bundles the custom libraries and models. Install the standard KiCad 9 libraries to display the standard parts.
- KiCad 9.0.9 reports **0 ERC findings, 0 DRC findings, 0 unconnected items and 0 schematic-parity issues**. The relocated-project check repeats the electrical checks and exports a populated STEP. See [ERC](evidence/ERC.json), [full DRC](evidence/DRC.json) and [portable project checks](evidence/portable-open-check.json).
- The [placement map](evidence/placement.png) shows the actual routed board. Review the [18-probe fixture screen](evidence/probe-screen.csv), [BOM](manufacturing/BOM-Rev3N-review.csv), [placement file](manufacturing/CPL-Rev3N-review.csv) and [review CAM](manufacturing/CAM-Rev3N-review.zip). The four optional D8/C30 paste apertures are suppressed. Their copper and solder-mask openings remain available for manual assembly.
- See [logic and bring-up findings](evidence/rev3n-final-logic-review.md), [power comparison](evidence/power/) and [assembly measurements](manufacturing/manufacturing-checks.json). The router and layout could only be assessed in CAD. Physical probe clearance depends on the open fixture and antenna lead routing.
- Review the [matching 3N enclosure](../../case/rev3n/) or the [first-article 3L-C2 enclosure](../../case/rev3l-c2/). Choose the base and lid together. The two PCB sizes need different case bodies.

## Factory and bench gates

Seventeen fitted bodies are within the assembly vendor’s 2.5 mm edge guideline. Factory handling, the RJ45’s intentional overhang, through-hole work, production-file/component-orientation review, actual finished stackup and fees remain open for these specific exports. The 3N variant has no confirmed assembly or combined enclosure quote. The rear QR was checked in CAM; physically scan the first article with the intended mask and silk.

Use USB with the appliance lead disconnected. Start with an isolated, current-limited simulator. Check both local eFuse OUT waveforms under startup, handoff and fault interruption, module 5 V and 3.3 V minima under radio load, input logic levels and whole-board thermals on both module variants. Verify case retention, BOOT/RESET travel, the actual cable boots and antenna performance on a first print. No powered test, factory acceptance or production order is recorded for this prototype.
