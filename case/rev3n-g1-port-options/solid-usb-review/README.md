# Rev 3N-G1 solid-wall enclosure

Use the common smoky base and select the frosted-white lid for your module and antenna. C3 supports a flat adhesive antenna or the side-mounted SMA connector. C6 also supports the onboard antenna. The current family has five lids. Each installed enclosure uses one base, one lid and three clear light guides. The optional removable carrier lets you print the guides together.

## USB and firmware

The USB connector remains on the socketed XIAO. For a fresh board, program the loose module with a USB data cable before seating it in the carrier. Disconnect the appliance cable before servicing a seated module over USB. The project C3 and C6 profiles include Wi-Fi and password-protected ESPHome OTA. Once the device joins Wi-Fi, choose wireless installation in ESPHome Device Builder for later updates. If firmware or network settings prevent wireless access, open the case and use USB for recovery. On C6 set the firmware antenna selection to match the lid and the installed antenna.

[Project ESPHome configuration](https://github.com/Dr-Crow/esphome-ge-laundry-uart/blob/4d17b99f76ba23d31fd75727e27069fe37b33184/firmware/shared-rev3c/packages/common.yaml) · [C6 antenna selection](https://github.com/Dr-Crow/esphome-ge-laundry-uart/blob/4d17b99f76ba23d31fd75727e27069fe37b33184/firmware/shared-rev3c/packages/c6-rf.yaml) · [ESPHome installation](https://esphome.io/guides/faq/#how-do-i-install-esphome-onto-my-device)

## Printing and initial fit

Use the files under print/ with the lid roof-down and the base floor-down. Print the three optical guides in undyed clear material. Check the fit and retention of the antenna lead in the printed clip before installing the electronics. Keep the lid supported on opening to avoid loading the small module connector.

If magnets are wanted, dry-fit the 8 × 2 mm discs in their seats, glue them from inside and allow the adhesive to cure before loading the board. The same base works with empty seats.

The released BOOT and RESET cap heights depend on header seating. Measure both from the carrier PCB and use calibration/calibrate_final_buttons.py for a separate adjusted STEP/STL when needed. With the assembled unit unpowered, confirm each switch is open at rest, closes before its printed stop and releases independently. Confirm cable seating and release with the real booted RJ45 patch cord, lid retention after repeated openings, and RF performance in the installed orientation. The shell and connectors have no verified ingress rating.

## Retaining the coax

Both cabled antenna options use the same printed finger on the same long wall (the left wall when looking into the USB end with the board upright). Seat the flat antenna in its sidewall mounts, or fit the side SMA through the white lid and tighten the external washer and nut. Dress the flexible coax along the inside wall. Slide the jacket upward past the beveled toe until it lies between the long finger and the wall. To remove it, gently ease the free end away from the wall and slide the jacket down. The cable can move along its length. The connector and sleeve stay outside the clip.

The relaxed entry is 0.75 mm. The modeled 1.13 mm FPC and 1.18 mm SMA jackets require about 0.38 and 0.43 mm opening, respectively, during insertion. In the seated position the toe returns beneath the cable. Thirty-six seated routes cover both module types, antenna leads of 78/80/82 mm or 98/100/102 mm and three stack heights. The smallest sampled jacket-to-finger clearance after numerical allowances is 0.309 mm. These checks describe the proposed cable dressing. Grip, user insertion force, spring life, layer adhesion and print dimensional error require an actual printed sample. A long open shelf did not provide this capture.

For the side-SMA options, point the loose U.FL head along the shown approach before gently snapping it onto the board. The model reserves a straight 17.25 mm for the barrel-side sleeve. Keep tension off the tiny U.FL connection during closure and reopening. The onboard C6 uses a plain lid with no coax clip.

## Width and closure

The carrier measures 59.944 × 27.432 mm. The assembled case measures 67.270 × 33.682 × 31.900 mm in CAD. Along the straight part of the carrier, the left wall when viewed from the USB end moved 0.70 mm toward the PCB. Both sides now have 1.20 mm nominal clearance at the PCB edge. Higher up, the wall tapers back to leave space for the installed antenna and its mounts. The full outside width decreased by 0.45 mm from 34.132 mm. The lower sidewall is 1.80 mm thick. The trimmed upper sidewall is 1.23 mm thick. The three magnet seats fit in their existing locations.

Seat the PCB on the supports in the smoky base. Lower the white lid vertically, aligning the perimeter lip with the base and pressing both long sides home. Four molded friction catches, two per long side, retain it. The nominal side engagement is 0.10 mm. Ease the long sides apart evenly to remove the lid and support the antenna lead. The optional glued magnets attach the case to a steel surface.

The USB end is a continuous 1.80 mm wall. It has no connector tunnel and the base has no USB screen. The module and its two switches stay accessible when the lid is lifted. The RJ45 boot-body and latch-guard gauges retain 0.50 mm and 0.41 mm clearance in CAD. Verify latch release with the actual Monoprice boot and check engagement of the external SMA nut against the thinner wall on a first print.

PrusaSlicer 2.9.7 sliced the oriented native exports with a 0.4 mm nozzle, 0.20 mm layers and PETG. The base sliced without a warning with supports disabled. The five lids and optical guides reported bridging, overhang or adhesion warnings with supports disabled. All ten print files sliced without a reported stability warning using same-material snug supports and a 3 mm brim. Check that supports can be removed cleanly around the spring fingers, buttons and light guides on the first print.

The width check and final fusion reference two STEP serializations for the intermediate C3 flat-antenna lid. The intermediate export receipt records the SHA-256 used by the fusion. The final assembly checks and print files identify the delivered shells directly.
