# Rev 3N-G1 shell finish review

Choose a lid for the installed XIAO and antenna. C3 supports side SMA or internal flat antenna. C6 also supports its onboard antenna. The five lids share one smoky base and a solid white USB end. The bare assembled shell measures **67.164 × 33.682 × 31.900 mm**. The board measures **59.944 × 27.432 × 1.6 mm**. These are prototype print files.

## Changes visible in the model

- The 56 mm long, 0.25 mm deep groove in the antenna-side base wall is filled flush. The USB end of every lid was trimmed to the surrounding face, removing the two 0.106 mm proud pads. The STEP and print mesh both terminate on that plane.
- The obsolete USB upright is gone across its full 16.56 mm span. Sections of the base confirm open space between the former upright location and the inside of the end wall. The floor, board locating pegs, and perimeter lip remain.
- The retaining finger on the left wall is 1.60 mm wide along the cable, increased from 1.10 mm. Its 0.60 mm bending thickness is unchanged. Slip the flexible jacket up past the beveled tip. The tip returns under the cable, so a wall-mounted unit can be oriented either way. Support the lid while opening it. The clip is for dressing the lead; the SMA bulkhead takes antenna load.

A section through the previous finished assembly measured **0.63 mm** at the entrance. The earlier 0.75 mm figure used the clip generator's wall datum. The entry now measures **0.75 mm against the actual wall**. The nominal 1.13 and 1.18 mm jackets require 0.38 and 0.43 mm of opening. The 36 seated cable paths across module types, lead lengths and header heights leave a minimum 0.309 mm sampled clearance after numerical allowances. Actual insertion force, retention and flex life depend on the print.

## Why the side is wider above the PCB

The straight lower wall has 1.20 mm of clearance to each PCB edge, verified at six stations over 56 mm. Higher up, the side pocket houses the flat antenna. Moving the near magnet seat inward by 0.50 mm worked in a separate CAD trial with a refitted ring. The trial disc cleared the PCB underside by 1.65 mm. Outside width was still 33.682 mm. Moving the internal flat antenna and its wall inward by 0.25 mm reduced clearance to inductor L1 from 0.397 to 0.147 mm. At 0.50 mm the antenna envelope intersected L1. The fitted design keeps the current ring and the upper bay. See checks/magnet-and-antenna-width.json.

## What holds the board and the lid

Two short pegs pass through the board holes and two lower shoulders set its height. Two columns descend from the lid. Each has a short receiving bore at its lower end to slip over the peg. The ends stop 0.37 mm above the nominal PCB top to limit lift. The columns extend vertically from the roof to the board. The four side catches retain the lid. Magnets are optional. Drop the three 8 × 2 mm discs into the rings from above and glue them before seating the PCB.

I tried extending the bore through most of each post. With the same C3 external lid, 0.4 mm nozzle and supported PETG profile, the slice changed from 14.32 g / 1h 37m 19s to 14.17 g / 1h 34m 29s. The trial saved 0.15 g and 2 min 50 s. The supplied lids keep their existing locating geometry pending a first-print board lift and connector-load check.

## Printed pieces and service

Each enclosure uses one base, one lid and three separate clear light guides. The angled rods route light from the individual WIFI, AUX and BUS LEDs to the aligned roof windows. Separate guides limit optical bleed. Print them individually with supports, or together on the optional sacrificial carrier, then trim and install them separately. The carrier is a printing aid. It adds no installed piece. The three individual guides use 0.42 g combined in the supported slice, or 0.51 g printed on the carrier. Actual brightness, bleed and attachment require testing.

Use the supplied orientations. PrusaSlicer 2.9.7 sliced all ten STL options with a 0.4 mm nozzle, 0.20 mm layers, same-material snug supports and a 3 mm brim without a reported stability warning. The base alone also sliced without supports. Support-free lids and guides had print warnings. Confirm that the supports come away cleanly from the spring arm, buttons and guide necks.

Install ESPHome on a fresh loose XIAO over USB. After Wi-Fi provisioning, the project supports password-protected wireless updates. Disconnect the appliance cable before opening for USB service. If the actual header stack changes switch height, use the included calibration script on the registered nominal STEP. Check both switches are released at rest and operate independently.

Confirm fit on a first print with the actual module, booted RJ45 lead, and chosen antenna. Check cable retention in multiple orientations, enclosure closure and board play, SMA fastening, light-guide brightness and installed RF range. These files have no physical fit, fatigue or ingress qualification. The mechanical revision changes no PCB fabrication or assembly files.

[Previous registered shell set and CAD](https://github.com/Dr-Crow/esphome-ge-laundry-uart/tree/98217badc3792b40a65f070c970915534040adbe/case/rev3n-g1-port-options/solid-usb-review) · [ESPHome firmware configuration](https://github.com/Dr-Crow/esphome-ge-laundry-uart/blob/4d17b99f76ba23d31fd75727e27069fe37b33184/firmware/shared-rev3c/packages/common.yaml)

## Rebuild

The complete ZIP contains a Python recipe in source/. Extract the registered shells/ from the previous solid-wall ZIP linked above. With Python and cadquery-ocp installed, run `python source/refine.py path/to/previous/shells output-directory`. The recipe verifies the six input file hashes. Rebuilt volumes, centers of mass and extents were compared with the delivered models. The registered CAD files and the bed-oriented print files use different coordinate frames.
