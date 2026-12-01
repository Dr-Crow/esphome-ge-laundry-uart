# Rev 3N-G1 enclosure and print guide

Choose a lid for the installed XIAO, the antenna, and USB access. Choose a base for how the case will be mounted. The external antenna connector stays on the long side of the white lid. All dimensions are millimetres. These are unprinted first-article designs for the 59.944 × 27.432 mm 3N-G1 carrier.

## What to print

1. Print one frosted white or clear lid. Choose **c3-external** or **c6-external** for the side SMA, **c3-fpc** or **c6-fpc** for an internal flat antenna, or **c6-onboard** for the module’s ceramic antenna. The C3 needs an antenna connected to its miniature socket.
2. Choose **open** to plug a cable into the assembled case, or **closed** for a continuous wall at the USB end. The closed version needs its lid removed for USB service. Disconnect the appliance lead and any powered debug equipment before connecting a computer.
3. Print **base-common** in smoky black for either an empty base or top-loaded glue-in magnets. Choose **base-embedded** only for the pause-print option. Print one each of **D4-WIFI**, **D5-AUX**, and **D6-BUS** in undyed clear. The light guides and printed BOOT/RESET controls stay in the lid. The three light guides are separate pieces.
4. Consult the button-fit section before choosing the stack-height variant. The STL download buttons in the Atlas select the nominal 11.00 mm version. STEP and STL use assembly coordinates in millimetres. Orient each part appropriately in the slicer.

For a three-piece print submission, use the [optional clear guide carrier](print/guide-carrier/README.md) with the regular lid and base. Trim the carrier away before seating the three guides.

## Connector openings

![Previous and revised openings](port-comparison.png)

The RJ45 end is sized for a full-boot Monoprice Cat6 patch cable. The revised CAD gauge leaves 0.50 mm at the boot body and 0.41 mm at the latch guard. The first print must allow the cable to click in and release by fingertip. See [RJ45 full-boot fit](BOOT-FIT.md) for the engineering allowances and manufacturer drawing.



The appliance end has a contoured lip beside and above the RJ45 body, a blind return below the board, and a lower pocket for the latch guard. The open USB end admits the molded cable shoulder and has a narrower opening at the metal receiver. Running clearance accommodates cable overmolds, plug release and the supported socket stack. Choose the solid USB wall for the least exposure. The PCB, appliance jack, module sockets and USB receptacle are unchanged.

CAD clearance or an obstructed sightline does not establish protection against cooking oil, dust, drips or cleaning fluid. The appliance jack still has an open contact cavity and the shells have a seam and printed button slots. Keep the unit away from splash and drip paths. No IP rating, gasket test or environmental qualification is claimed.

## Assembly

The base has two locating pins and lower shoulders supporting the PCB. The Ø2.46 pins pass through Ø3.2 carrier holes. Two hollow lid posts align over these pins with about 0.37 mm nominal clearance over the PCB. Four friction detents retain the shells. Check that the carrier seats on both shoulders and never use either connector or the module buttons to force the lid closed.

For a side-mounted antenna, insert the Taoglas CAB.G11 standard SMA-female bulkhead through the printed lid hole from inside. Seat the keyed body with the gasket on the inside, then fit the washer and nut outside. Support the metal body while tightening and when fitting a matching SMA-male antenna. Guide the stiff factory sleeve into the open printed keeper from the side. Let the free microcoax form a loose bend and mate the U.FL plug vertically by its head. The keeper guides the sleeve; the bulkhead takes the external mechanical load. Check actual tightening torque and cable slack on the print.

For the internal flat antenna, locate the supported Seeed A-01 type in the retainer along the **inside long wall** of the white lid and dress the lead using the drawing in the Atlas. Check its actual dimensions, adhesion, feed position and bend clearance. For C6 select the onboard antenna in firmware when using the onboard-only lid. Set `c6_external_antenna: true` when either an internal flat antenna or a side SMA is connected to the module’s antenna socket.

The Atlas **Explode** control lifts the carrier and lid for inspection. It hides the flexible lead between moving parts. To open a real cabled case, unplug the appliance, USB and powered debug equipment. Support the lid and release the miniature connector by its head before moving the lid away.

## Magnet bases

The standard print is **base-common.stl**. Three integral circular rims rise 1.25 mm from the inside of the original floor. The inside diameter is 8.4 mm. The outside floor stays smooth and the assembled exterior remains 67.144 × 35.432 × 31.9 mm. Leave the rings empty or install three separately purchased 8 × 2 mm discs in the same print.

For magnets, dry-fit the discs with the PCB out. Apply a small amount of adhesive suitable for the magnet coating and printed material to each seat, press the disc flat, and let it cure fully. Check that all three discs are secure, then lower the PCB onto its locating pegs and close the lid. The 1.4 mm plastic floor separates the magnets from the appliance. Check holding force and sliding on the intended surface before relying on it. Check radio range and power-converter behavior on the fitted prototype.

The modeled 2.0 mm disc and 0.15 mm cured glue leave **1.50 mm** below the carrier. Both registered module assemblies and through-hole pad envelopes were screened at all three rings. Inspect actual lead lengths, solder and glue height before closing the first print. The two original PCB support posts still carry the board. A disc or rim touching the PCB indicates a fit problem. For a manufacturer-printed case with magnets, use this top-loading common base. The previously published smooth base and underside-pocket base remain in the archive as historical options.

The embedded design has enclosed cavities for a paused filament print. Slice with the bottom down. Check the layer preview and pause after the pockets are tall enough for the actual magnets and before their first roof layer. Seat each disc below the nozzle path, secure it against movement, and resume. Test for pull-out, slip, clearance, and radio performance on the actual mounting surface. Keep loose magnets away from children.

## Button fit and first power

A valid supply starts the programmed module automatically. RESET restarts it. To enter the download bootloader manually, hold BOOT, tap RESET and release BOOT. Both functions are useful for development and recovery. Neither button is required for normal power-up.

Measure the gap from the **carrier PCB top to the module PCB underside** beside both headers, with the module fully seated. Use the lid for the exact radio. The nominal print assumes 11.00 mm. Low (10.35 mm) and high (11.65 mm) samples and the parametric build are in the archive. These are examples at measured heights, not ranges. Intermediate stacks can need their own print. For a tilted module, inspect both switch locations directly and correct uneven header seating before relying on one shared height.

The separate printed flexures have Ø1.04 mm tips. At a matching modeled stack, nominal rest gap is 0.25 mm; modeled stop travel is 0.40 mm on C3 and 0.36 mm on C6. That leaves 0.15 mm and 0.11 mm respectively after first contact. Actual switch make travel, print tolerances, post clearance and seated height can change whether it operates or stays pressed. The design needs an unpowered test on each actual module before enclosure acceptance.

With **every cable disconnected**, use the PCB’s safe accessible switch contacts or the module’s labeled reset/boot test points per its schematic and a continuity meter. Record each switch’s released and pressed readings with the bare module, then repeat with the fully seated lid. Check both buttons at rest against the bare-module released readings, press each separately, and verify it reaches the same pressed state and releases cleanly. Repeat in the intended mounting orientation and with modest side pressure from the cables. If the lid holds a switch down, the press cannot make the contact before the stop, or the PCB rocks, correct the fit before power-up.

## Indicators

| Lens | Fixed color | Current shared ESPHome firmware |
| --- | --- | --- |
| WIFI | Green | Follows Wi-Fi association. |
| AUX | Red | Starts off. Exposed in Home Assistant as **Red LED**, available to automations. |
| BUS | Yellow | A valid GEA packet has been received in the previous 30 seconds. |

These are three single-color LEDs driven by separate PWM channels. Firmware can dim, blink or reassign each one. Wi-Fi and bus status are refreshed once a second. Disconnecting the bus can leave BUS lit until the packet window expires. Maximum output in the current configuration is 4% green, 4% red and 6% yellow. Actual brightness and light bleed depend on the print. [Firmware](https://github.com/Dr-Crow/esphome-ge-laundry-uart/blob/838052d57cbac0aebdfed3f3e0861e8cf851864c/firmware/shared-rev3c/packages/common.yaml) · [GEA packet timeout](https://github.com/mguaylam/esphome-gea/blob/95cf5a6fa4b006b25533a4ce7a95cad749a740d4/components/gea/gea.h#L230)

## CAD checks and rebuild

The archive contains the common base plus the previous 36 matching STEP/STL pairs, the assembly fit reports and editable generators. The checks read the exported files back, tested closure on all 30 nominal configurations, and compared lid geometry against the registered connector, antenna and guide models. Slight contact at the existing friction detents and the modeled external washer seating face is documented in the evidence. For detailed stack measurements and independent calibration of BOOT and RESET tips, see MECHANICAL.md in the archive.

For a rebuild, extract the pinned [Rev 3N stock](https://github.com/Dr-Crow/esphome-ge-laundry-uart/tree/f38f94cb06475664713c0ba7486d475deff526b8/case/rev3n), [side hardware](https://github.com/Dr-Crow/esphome-ge-laundry-uart/tree/8a5627ce148d87886fdb38be22e918d268d4de7f/case/rev3n-g1-side) and [direct-SMA case](https://github.com/Dr-Crow/esphome-ge-laundry-uart/tree/e98fee6e2c0d07b72de6eb859e29880cd86a6a4f/case/rev3n-g1-simple) ZIPs. Set GE_CASE_INPUTS to a directory containing stock/3N/common-base.step, prior/reference/ and simple/build.py from those archives. In a Python environment with cadquery-ocp and NumPy, use these commands from the archive root.

```sh
python source/build_family.py models --stack 10.35 11.00 11.65
python source/validate_family.py models
python source/integrated_fit.py models
```

The base update is a postprocess on the exported plain base. The exact common-base STEP, STL, CAD checks and generator are included. After the original family build, run the following command from the archive root.

```sh
python source/common_base.py models/base-plain.step models/base-common
```

Apply the full-boot finish to all base and lid variants after the common-base build. Use a separate output directory and print from it.

```sh
python source/fullboot.py models final-models
python source/validate_family.py final-models
python source/check_fullboot.py final-models/base-*.step final-models/lid-*.step
```
