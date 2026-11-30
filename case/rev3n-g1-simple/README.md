# 3N-G1 simple side-antenna case

Choose the C3 or C6 lid to match the installed XIAO. Both versions use the same smoky base and the same three clear light guides. The white lid carries the standard SMA female antenna connector directly through its long side. On the outside you see the connector, its washer and its nut. The small reinforcement around the hole is molded into the inside of the lid.

The USB-C end has one rounded, flared opening for the plug shoulder. The RJ45 end has one opening for the appliance plug with a thumb notch underneath for the latch. The enclosure still has printed BOOT and RESET buttons and the aligned WIFI, AUX and BUS indicators.

[Download the C3 and C6 STEP/STL files and fit evidence](GE-3N-G1-simple-case.zip)

![C3 enclosure with SMA nut and washer](c3-overview.png)

[USB-C end](c3-usb.png) · [RJ45 end and latch notch](c3-rj45.png) · [C6 with reference antenna attached](c6-antenna.png)

The straight-on views show the working clearance around each connector. Part of the board edge is visible with the plugs removed. The USB receptacle sits about 4.3 mm behind the outside wall, so its opening admits the molded cable shoulder.

## Print and fit

Print one **common-base** in smoky black, one **lid-c3** or **lid-c6** in frosted white, and one each of **D4-WIFI**, **D5-AUX** and **D6-BUS** in undyed clear. STEP and STL files use millimetres. Each complete case has five printed pieces. The rounded shells use the existing friction closure. The stock marking on the roof identifies the 3N family and radio.

Fit the Taoglas CAB.G11 through the lid from inside with its flat facing +X (toward the USB end). Keep the gasket on the inside, slip the washer on outside, and gently tighten the nut while supporting the metal body. Install the guides, seat the radio on the carrier, and connect the miniature antenna plug squarely. Dress the lead in a loose curve with the factory sleeve straight. Check it clears the rim and the buttons before closing. C6 with an external antenna uses the firmware setting `c6_external_antenna: true`.

**The lid is tethered to the radio.** With the appliance lead, USB and any powered debug equipment disconnected, support the lid as you open it. Stop if the antenna lead pulls tight. Release the miniature connector by its head before moving the lid away. Check the available service slack, full plug seating, latch release and button return on the first print with the actual cable and radio. The electrical board and the earlier PCB quote are unchanged.

## CAD evidence

The 3N-G1 carrier is 59.944 × 27.432 mm. The shell is 67.144 × 35.432 × 31.9 mm before antenna hardware. The side hole stays at X28, Z22.45. Both external versions use the CAB.G11 vendor barrel model, including its single flat and seal seat. The inner annular pad restores the 2.65 mm local wall thickness used to register this connector. The outer SMA washer bears on the original flat sidewall.

The receiver opening passes the archived USB-IF overmold sweep and the two jack gauges cover the boot and its lower latch guard. The port edges, closure surfaces and original base come from the rounded 3N source. The add-on material on both lids is confined to the outboard side of the PCB at the antenna mount. The CAD receipt includes intersection volumes with the three light guides, each nominal closed-lid cable route, both SMA seating limits and the nut and washer. A 0.013 mm³ washer overlap at its seated face corresponds to 0.0004 mm of rounding in the supplier model. The Gerbers, connector positions and electronics are unchanged.

These checks apply to the modeled parts and cable shapes. Real harness boots, SMA torque in printed plastic, the movement of the unsupported cable during opening, LED brightness and RF performance still need samples. The old cassette's PARK/lid-lift qualification applies only to that older enclosure.

## Rebuild

The stock archive is [the rounded 3N case](https://github.com/Dr-Crow/esphome-ge-laundry-uart/blob/f38f94cb06475664713c0ba7486d475deff526b8/case/rev3n/GE-3N-enclosure-review.zip), SHA-256 `896bf6822d92b0660f382bce7224629c3cd6b9e2c8da66e670f4df975d88367e`. The registered hardware and pigtail reference solids come from the [previous G1 study](https://github.com/Dr-Crow/esphome-ge-laundry-uart/blob/8a5627ce148d87886fdb38be22e918d268d4de7f/case/rev3n-g1-side/GE-3N-G1-side-SMA-review.zip), SHA-256 `3d1bd661bc5998ccfbce721a6c5956210b5a33c74d4cbaf2c76714adc9dd9248`.

The build uses Python 3.12 and cadquery-ocp-novtk 8.0.1.1.0. The mesh checker also uses NumPy. Extract the original stock to stock/ and the previous study to prior/, then run:

```sh
python build.py stock/3N output
python check.py stock/3N prior output
python verify_prints.py output
```
