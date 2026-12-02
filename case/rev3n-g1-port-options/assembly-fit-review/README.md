# Rev 3N-G1 enclosure and assembly fit

Print one smoky base, a frosted white or clear lid for your XIAO and antenna, and three clear LED guides. The USB end is closed. Program the loose module before assembly. For subsequent USB service, disconnect the appliance lead and open the lid. The PCB is **59.944 × 27.432 × 1.6 mm**. The assembled shell is **67.164 × 33.682 × 31.900 mm**, excluding external antenna hardware. Physical fit and powered testing are pending.

[Assembly instructions](../../ASSEMBLY-3N-G1.md) · [Print settings and material estimates](PRINT.md) · [Before and after sections](enclosure-sections.png) · [All native models and evidence](GE-3N-G1-assembly-fit.zip)

| Module | Internal flat antenna | Side SMA | Onboard ceramic |
|---|---|---|---|
| XIAO ESP32-C3 | [C3 flat](select/c3-fpc-closed.zip) | [C3 SMA](select/c3-external-closed.zip) | — |
| XIAO ESP32-C6 | [C6 flat](select/c6-fpc-closed.zip) | [C6 SMA](select/c6-external-closed.zip) | [C6 onboard](select/c6-onboard-closed.zip) |

## What changed and why

| Marked area | Finding and change | Verification |
|---|---|---|
| Closed USB wall | The last revision shaved the exterior flush. Two 1.95 mm-wide roots from that original port closure still protruded 2.784 mm into the case and interrupted the rounded corner. The five lids now follow the original curved wall profile through their full height. The C6 button stops extend into the repair area and have been preserved. | Both moving leaves on each lid retain their geometry. The repaired end stays at least 3.79 mm from the C6 leaves and 20.89 mm from the C3 leaves at the sampled positions. Test button contact and return unpowered with your actual socket stack. |
| Glue-in magnet ring | The ring nearest the sidewall merged into it by 0.35 mm. Its center moved inward 1.30 mm. That leaves 0.95 mm clean space from the ring to the inner wall. A larger trial move left only 0.059 mm of lateral allowance at the jack's plastic boardlock. | The final position leaves 0.269 mm of modeled allowance there. The disc sits 1.50 mm below the nominal PCB with a 0.15 mm glue layer. The tolerance screen gives 3.08 mm of lateral clearance to the nearest fitted conductive pad after solder and registration allowances. Keep TP4 free of protruding pins or wires when this magnet is installed. |
| RJ45 and cable boot | A 0.63 mm slit between the lower return and the sill was real. The upper lip also had a recessed seam. The plastic now joins across each end-wall section and the rounded, flared latch pocket admits a wider boot guard. | The original body and guard gauges clear by 0.500 and 0.411 mm. A separate 14.2 × 15.5 mm envelope based on an MH Connectors drawing interfered with the old sill and clears the new one by 0.303 mm at the assumed seated height. Try the actual cable for click, release and finger access on a first print. |
| Far edge of PCB | The two holes on one side locate the carrier. Two tapered rests on the opposite side now limit downward flex at the jack and near the socket. The printed flat tips are 2.20 and 1.50 mm across and sit 0.10 mm below the nominal PCB underside. | Both clear fitted solder pads in the registration screen. At the limit of placement tolerance, the socket-side rest can touch intact solder mask above a trace. Smooth both contact faces and inspect the first board for rocking and witness marks after plugging in the cable. |

The two posts from the lid limit upward movement at the mounting holes. Four friction catches retain the lid. The base drops onto a flat print bed and rests flat on the mounting surface. The new tapered internal rests add support without adding a printed piece. The long side of the lower shell has 1.20 mm clearance to the PCB on each side in the established straight section. Moving the upper wall and the current flat-antenna envelope inward by 0.50 mm at the same height intersects L1. The magnet change provides glue access while preserving the flat mounting face.

The common base has three rings for optional 8 × 2 mm discs. Glue from above, remove squeeze-out and allow full cure before fitting the PCB. The nearest disc remains 3.55 mm from the L1 envelope. Compare startup, ripple under load, inductor temperature and radio link with discs installed and absent on the intended steel surface. The first print can use the empty base.

The side SMA and flat-antenna lids use the same sidewall finger for the flexible coax jacket. Secure the SMA bulkhead with the fitting's washer and nut, support the lid during service and keep slack out of the button travel. The C6 onboard option needs no pigtail. The three independent light guides bring WIFI, AUX and BUS into a straight row. The optional sacrificial guide carrier prints them as a group. It adds no installed part.

## Evidence and first print

The complete archive includes registered STEP and STL shells, build-plate-oriented print meshes, reference geometry, a rebuild recipe, first-print checks and button calibration. Source input was the six native shells at the pinned previous revision. The initial sectioning, support and switch checks identify their intermediate STEP inputs. The RJ45 and final assembly results identify the combined output.

- [Shells, closures and cable gauges](checks/assembly.json)
- [Magnet, board rests, underside features and allowances](checks/base-checks.json)
- [RJ45 sections and plug envelopes](checks/jack-screen.json)
- [Final USB-end geometry and moving switch checks](checks/usb-final-review.json)
- [Revision-specific schematic and PCB manufacturing audit](../../../pcb/rev3n-g1/evidence/final-design-review/PCB-REVIEW.md)

Check fit on an unpowered populated board, including the highest solder tail and actual header height. Confirm the module buttons release, the cable clicks and releases without moving the carrier, the lid closes at all four catches and the guides seat without preloading the switches. Test electronics first on an isolated, current-limited simulator. These prototype shells have openings at the real jack, switches and seam and carry no ingress rating.

[Previous enclosure source](https://github.com/Dr-Crow/esphome-ge-laundry-uart/tree/042f445254e4df759bd1a116394a033f1e53f997/case/rev3n-g1-port-options/shell-finish-review)

For a section through the latch and the source of the two boot dimensions, see the [RJ45 fit study](checks/JACK-REVIEW.md). The [underside CAM screen](checks/rests-CAM.json) uses the actual solder-mask openings, silkscreen and drills to check the two new contact lands. The [switch travel check](checks/usb-final-switch-travel.json) uses the final combined lids. A module soldered low in its headers may run out of button travel before the switch closes. Measure the stack with the power off and use the included tip-height calibration if needed.

At the antenna side, the case extends 3.25 mm past the PCB outline, versus 3.00 mm on the opposite side. The upright flat antenna has 0.35 mm available above it. Raising it far enough to clear the inductor would require 1.45 mm even with zero clearance. On a 0.25 mm translation grid the full antenna reservation also interfered on the C3 roof at every tested position. The C6 roof offered several static positions, with only 0.15 mm lateral margin at the best one tested. The selected family keeps one base for both modules. See the [antenna placement study](WIDTH.md).
