# PCB revisions

This directory keeps every board revision in a separate package so source files, manufacturing files, and review files do not get mixed between revisions.

[Back to the project overview](../README.md) · [Enclosures and assembly](../case/README.md)

> [!IMPORTANT]
> Every revision needs its own source, electrical, assembly and physical qualification before a new build. Rev2.2 retains unresolved regulator/current and protection limits; it is not a released fallback. Older packages remain for review and project history.

## Current prototype candidates

All three use a 1.6 mm four-layer carrier, top-side placement and 74 fitted references. Each retains the protected inputs with C31/C32, the socketed XIAO C3/C6, JP1/JP2, J7 and 18 test points. Use files from the same row. The cases and placement coordinates are revision-specific.

| PCB | Why keep it | Editable project and factory inputs |
| --- | --- | --- |
| [3N-G1](rev3n-g1/README.md) · 59.944 × 27.432 mm | Compact first article. Ground rerouting brings the modeled feed plus return drop to 43.89 mV at 0.60 A. Its buffer bypass loops and two longer signal routes need scope measurements. | [KiCad project](rev3n-g1/design/GEA-Adapter-Rev3N-G1.kicad_pro) · [CAM, BOM and corrected JLC placement ZIP](rev3n-g1/manufacturing/Rev3N-G1-JLC-quote-files.zip) · [Validation](rev3n-g1/evidence/) |
| [3L-C2](rev3l-two-local/README.md) · 65 × 30 mm | Electrical fallback. The same model gives 38.85 mV, with shorter local U4/U5 bypass loops. The prior five-board quote matched 3N-G1. | [KiCad project](rev3l-two-local/design/GEA-Adapter-Rev3L-C2.kicad_pro) · [CAM, BOM and native CPL](rev3l-two-local/manufacturing/) · [Validation and fixture evidence](rev3l-two-local/evidence/) |
| [3K-C2](rev3k-two-local/README.md) · 70 × 32 mm | Larger fallback for factory handling or bench work. Its body-to-edge screen flagged 15 parts, compared with 18 on 3L-C2 and 17 on 3N-G1. | [KiCad project](rev3k-two-local/design/GEA-Adapter-Rev3K.kicad_pro) · [CAM, BOM and native CPL](rev3k-two-local/manufacturing/) · [Validation](rev3k-two-local/evidence/) |

The recorded JLC draft for five assembled 3N-G1 carriers was **$77.74 before shipping and tax**, on 1 oz outer / 0.5 oz inner copper. It excludes modules and cases. Seven fitted references initially came up unchecked. For a fresh review, verify all 74, the outward jack and its hole registration, vertical J7 and both socket rows. Request handling and through-hole confirmation for the near-edge bodies and 0.38 mm jack overhang. Keep factory marking off and verify the QR on a physical sample. [Quote configuration, exact hashes and placement corrections](rev3n-g1/manufacturing/JLCPCB-QUOTE.md)

The candidate reports document CAD checks. On the assembled first article, verify both eFuse outputs at startup, handoff and interruption, loaded rail minima, enclosed temperatures, logic levels and antenna performance. The 0.60 A modeled case and roughly 1.01 A nominal current limit represent different operating conditions. [Electrical evidence and bench gates](rev3n-g1/README.md#checks-and-remaining-decisions)

## What the folders mean

- `design/` contains the editable KiCad project. A `.pretty` directory under `footprints/` is a KiCad footprint library: it defines the exact copper pads, drill holes, silkscreen, and component outline used on the board. A project `fp-lib-table` maps the library name used by the board to that local directory so footprints resolve from a clean clone. A `models/` directory, when present, contains optional 3D component shapes.
- `manufacturing/` contains files sent to a PCB assembler. Gerbers describe the copper, mask, paste, silkscreen and board outline. Drill files define holes and slots. The BOM lists fitted parts. The CPL gives their positions, side and rotations.
- `validation/` contains files used to review the design, such as schematic PDFs, board views, drill maps, and ERC/DRC reports.
- `images/` contains photographs and explanatory renders used by documentation. Images are not manufacturing inputs.

## Revision archive

These design records stay at their original paths for QR codes, quotes, source hashes and prior builds. Terms such as “selected” and “candidate” in the original documents describe the choice at that revision. Use the current table above for a new prototype review.

| Revision | Status | Available material |
| --- | --- | --- |
| [Rev 3N](rev3n/README.md) | Original full-feature FirstBuild-size study | 3N-G1 supersedes this ground and feed layout. |
| [Rev 3M](rev3m/README.md) | FirstBuild-size 59.944 × 27.432 mm prototype; qualification open | Rev 3L circuit without TP1–TP18, J7/R48–R50 or the JP1/JP2 selectors (D3/D6 fixed in copper). 68 fitted parts. See the [compact ordering checklist](compact-review/ORDER-CHECKLIST.md) and [corrective review](COMPACT-FIX-REGISTER.md). |
| [Rev 3L-E](rev3l-efuse-eco/README.md) | Electrical variant of 3L; qualification open | Rev 3L plus one shared eFuse output capacitor (C31). 73 fitted parts. |
| [Rev 3L](rev3l-placement/README.md) | 65 × 30 mm compact prototype; qualification open | Same circuit as Rev 3J and 3K on a smaller outline, with printed C3/C6 cases. 72 fitted parts. |
| [Rev 3K](rev3k/README.md) | 70 × 32 mm compact prototype; qualification open | Same circuit as Rev 3J on a smaller outline, with printed C3/C6 cases. 72 fitted parts. |
| [Rev 3J](rev3j/README.md) | Shorter single-side prototype (Codex); qualification open | Rev 3I circuit on a 90.1 × 37.9 mm carrier with matched closed-USB enclosures. |
| [Rev 3I](rev3i/README.md) | Compact single-side assembly prototype (Codex); qualification open | Rev 3H circuit with all SMT parts on the top side. |
| [Rev 3H](rev3h/README.md) | Review candidate; qualification open | Rev 3G plus the J7 3.3 V listen-only GEA bus monitor header (R48–R50) and C16/C17 moved to a JLC basic part. Base with J7/JP3 tail pockets in `rev3h/case`. |
| [Rev 3G](rev3g/OPEN-FIRST.html) | Service prototype for review (ChatGPT); qualification open | Rev 3F with the cuttable JP3 5 V link (replaces R47), JP4 GEA3-TX mute link, plated TP4–TP7 probe holes and closed-USB lids. |
| [Rev 3F](rev3f/README.md) | Cost-down review (ChatGPT); qualification open | Rev 3E with 8 bypass caps moved to 0603 C14663, widened In2 power traces and split eFuse paste. |
| [Rev 3E](rev3e/README.md) | As-quoted probe-pad prototype; qualification open | The board of the 2026-11-25 JLC quote ($94.22 for 5): PIN3 overvoltage lockout, SRV05-4 ESD, TP12–TP18. Quote and cost review in `rev3e/`. |
| [Rev 3D](rev3d/README.md) | Candidate; qualification open | TPS259470A eFuse priority mux, PIN1 overvoltage lockout, SMF17A input TVS. |
| [Rev 3C](rev3c/README.md) | Selected socketed C3/C6 prototype; qualification open | Rated dual-input source, four firmware profiles, corrected stencils, factory trio, partial component previews and illustrated ordering guide. |
| [Rev 3B](rev3b/README.md) | Rated soldered-C3 alternative; qualification open | Native source, matched factory package, typed placement evidence and partial C3 previews; exact module stock remains a gate. |
| [Rev 3A](rev3a/README.md) | Rated integrated-C3 alternative; qualification open | Native source, matched factory package, reviewed USB shell slots/lands and placement evidence; assembler solder/retention review remains open. |
| [Rev 2.2](rev2.2/README.md) | Historical candidate; qualification open | Corrected KiCad source, matched factory package, and validation exports. |
| [Rev 2.1](rev2.1/README.md) | Historical; superseded; qualification open | Corrected KiCad source, source-bound supplier files, drill maps and explicit placement conventions. |
| [Rev 2.0](rev2.0/README.md) | Historical; qualification open | Restored editable source, regenerated current CAM and preserved original PCBA archive; current supplier BOM/CPL and rotations remain unqualified. |
| [Rev 1.0](rev1.0/README.md) | Historical; qualification open | Restored editable source, regenerated current CAM and preserved original Gerber archive; original purchasing/module/buck identity remains missing. |

> [!IMPORTANT]
> Historical RX/TX labels use an endpoint perspective; verify the exact ESP GPIO-to-adapter direction rather than inferring a hardware swap. The U1 supervisor has reported boot-loop issues on Rev2.1. Historical manufacturing packages are not qualified corrected sources.

Rev 2.2 addresses those known board-file problems but is not proven until assembled boards pass electrical, appliance, and enclosure testing. Keep the three matched files together for review; qualification and exact supplier process approval are still required before ordering.

The original seven revisions (Rev 1.0 to Rev 3C) have fresh full-severity native ERC/DRC and intended-rule checks with no findings. Source/CAM parity passes for all seven; complete source-bound BOM/CPL checks pass Rev2.1/2.2/3A/3B/3C. Rev1/Rev2's missing current supplier inputs remain explicit CI failures. All release gates remain open. See [validation](../docs/revision-comparison/VALIDATION.md) and the [finish plan](../docs/revision-comparison/FINISH-PLAN.md).

## Historical revisions

- Rev 0.1 had unconnected grounds discovered after ordering.
- Rev 0.2 corrected the grounds but needed a diode orientation bodge and resistor changes.
- Rev 0.3 added test points, an LED, a push button, and protection diodes; three boards were tested.
- Rev 1.0 added configurable resistors for inverted GEA2 serial signaling.
- Rev 2.0 introduced an assembly-oriented ESP32-C3 design.
- Rev 2.1 updated that design and migrated its source to KiCad 9.
