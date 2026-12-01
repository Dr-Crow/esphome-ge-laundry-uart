# GE Appliance Adapter Rev 3N-G1 enclosure · home-print prototype

Choose your XIAO, antenna and USB end in the Atlas. Each selected ZIP contains the same smoky base, the matching frosted-white lid, three clear light guides and a removable carrier option. The complete archive also includes both registered and print-oriented geometry. All dimensions are millimetres. The PCB is 59.944 × 27.432. The closed shell exterior is 67.164 × 34.132 × 31.900, excluding external antenna hardware.

## What changed

The roof-hung sleeve hook and central drip rib have been removed. The rib provided a splash baffle and had no board retention function. Keep this enclosure out of spills and grease spray. The open connectors, switches and seam have no ingress rating.

The side-SMA lid has a short open guide rooted in the far sidewall. The barrel flange, washer and nut take the load. The sleeve has 17.2 mm of straight cable departure in the nominal routing model. Lay the flexible jacket in the guide, keeping slack off BOOT and RESET. For the flat antenna, use the short flared shelf beside the film near the RJ45 end. The longest modeled C3 lead can pass above this shelf. Neither guide locks the cable. Leave slack and support the lid when opening it to avoid pulling the small module connector. The C6 onboard antenna uses a plain interior without a guide.

The low rear wall in the RJ45 latch pocket now joins both side cheeks and the front lip in the base. The channel beneath the cable remains open for the release tab. The boot body has 0.50 mm clearance and its latch guard has 0.41 mm in the Monoprice full-boot gauge. The connector sits on the board and the base holds the board. The jack does not require a friction fit against the shell. Check insertion, a positive latch, finger access and removal with your actual boot. The open USB option retains the white surround and a dark inner screen under the module. Its plug-shoulder gauge clears by 0.29 mm. The solid USB wall is an alternate lid.

All lids use one base. The wall moved in 1.30 mm on the older full-width case and a further 0.30 mm compared with the previous narrow flat-antenna trial. The lower antenna keeper was moved lengthwise by 7.50 mm. The maximum antenna envelope now clears the inductor L1 by 0.397 mm. The film clears the lid by 0.370 mm and the base by 0.460 mm in the seated model. Check lateral board play, adhesive and actual antenna thickness. The magnet rings already clear this wall. For magnets, put a small amount of adhesive in the three seats, insert 8 × 2 mm discs from inside, allow to cure, then seat the board on its supports and close the friction-fit lid. Each seat gives the nominal disc 0.30 mm radial clearance. The empty rings use the identical print.

The module-specific lids put BOOT and RESET above the switch centers in Seeed's C3 v1.3 and C6 v1.0 layout files. The C3 pair is at the far end of the module and the C6 pair flanks USB. The SMA boss would overlap the flat antenna film by 10.64 mm³ in a shared punch-out design. The supported combinations are C3 with side SMA or flat antenna and C6 with side SMA, flat or onboard antenna. Each comes with open or closed USB. Print one lid for the selected combination.

## Button fit on your actual headers

With the nominal switch height, the full-press C6 leaf clears the fixed white USB hood by 0.551 mm and the smoky inner screen by 1.618 mm. C3 clears those features by 17.731 and 19.401 mm. The CAD hard-stop travel is 0.40 mm on C3 and 0.36 mm on C6. Both assume a 0.25 mm released gap. That leaves only 0.11 mm to depress the C6 switch, equal to its nominal travel. Header seating, solder height, material and print error can cause a missed press or a permanently held switch. A nominal lid cannot accommodate the full ±0.65 mm stack range unaided.

Seat the actual module fully and measure each released switch cap from the top of the carrier PCB. For stacks within ±0.65 mm of nominal, the included Python/OCP utility adjusts each tip separately and writes a fresh STEP and STL. For example, from the selected C6 side-SMA zip, with both measured heights at 13.13 mm:

```sh
python calibration/calibrate_final_buttons.py CAD/lid-c6-external-open.step custom-c6 c6 --boot-height 13.13 --reset-height 13.13
```

Keep the original files. Reorient a custom lid with its exterior roof flat on the print bed. On the assembled, unpowered prototype, check that both switches are open at rest, make individually before the printed stop, release when let go, and repeat with the antenna lead dressed and USB plug installed. Stop if either switch is held closed at rest. No printed first article, tactile, fatigue or RF measurement has been completed.

### Cable clearance at the buttons

The initial C3 flat-antenna screen flagged a rectangular button keepout next to the U.FL connector. A second check used the actual free spring and pusher from the lid. In the nominal seated routing, the modeled flat lead clears both C3 leaves by 3.36 mm. The closer external-lead case is C3 BOOT at approximately 1.90 mm in the shipped geometry. The conservative clearance stays above 1.13 mm after allowing for lead length, stack height, tip calibration, full button stroke, an extra 0.25 mm around the jacket and sampling error. The registered SMA cable plug itself clears by 1.40 mm or more. See shipped-lead-motion.json, final-guides.json and sma-terminal.json for the separate checks. In the lead receipts, indices 0 and 1 refer respectively to RESET and BOOT on C3, and BOOT and RESET on C6. Route the physical lead before closing the lid and verify that flexing both buttons leaves the lead free.

## Home print and assembly

Use the STLs in `print/` in their supplied orientation. The base prints floor-down and the lid roof-down. The assembly uses five printed pieces. Print the three guides individually or print the optional guide carrier once and trim its three necks. This gives three items to print and five pieces to install. Keep the guides separate in the finished lid so light from one LED does not reach its neighbor.

PrusaSlicer 2.9.7 produced toolpaths on a 0.4 mm nozzle with 0.2 mm layers, three walls and 15% infill. The base sliced cleanly without supports. For a first home print, use ordinary removable same-material supports for the lid and guides. The tested profile used snug supports, 0.2 mm top contact distance and a 3 mm brim. All ten lids, the base and the guide alternatives sliced without reported warnings with this profile. Without supports the slicer flagged bridging or stability on the lids and guides. Remove support around the small springs and saddles carefully and verify free motion. Print-fit, cleanup effort, guide brightness and clip life remain first-article checks.

`checks/` records button registration and motion, width, lead geometry, native shell/gauge checks and both slicing passes. All ten final base/lid pairs have one valid CAD solid per shell, closed printable meshes and the same 0.279 mm³ designed friction-detent interference.

Seeed sources: [C3 files and hardware](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/) · [C6 files and hardware](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/) · [Alps SKTAAAE010 switch](https://tech.alpsalpine.com/e/products/detail/SKTAAAE010/).
