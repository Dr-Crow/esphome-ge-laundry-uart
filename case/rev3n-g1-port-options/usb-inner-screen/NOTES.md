# 3N-G1 enclosure review — connector and antenna details

## USB-C

The white outer surround is part of the lift-off lid. Its lower edge sits forward of the receptacle so the lid can clear it. This left a direct view underneath the ESP32 module. The revised smoky base has an integral inner screen behind the white surround. It stands ahead of the module PCB edge and behind the seated plug shoulder. It adds no loose piece. The screen is 0.68 mm thick in its upper region, with a thicker foot. Check the thin wall against the selected print process.

The two base files are specific to side SMA and narrow side FPC respectively. Both retain the existing inside magnet rings. Each bundle includes its matching open-USB C3 and C6 lids, guides and the appropriate base. Physical fit is unverified.

- The screen is at x = 59.45–60.13 mm. The front of the modeled module PCB is at 59.0917 mm. The USB shoulder gauge begins at 60.4246 mm. Screen-to-gauge clearance is 0.2946 mm.
- Screen-to-lid clearance is 0.24 mm. Existing static case-closure intersection remains 0.279 mm³. Each base exports as one valid CAD solid and a watertight print mesh.
- Both the USB end of each lid rising past the screen and the installed module rising out of its base were swept vertically through 35 mm. Module heights sampled were 10.35, 11.00 and 11.65 mm. No added contact was found.
- An orthographic ID render tests the central band below the module, at nominal stack height, straight in from the cable end. All four new combinations hide the previously visible electronics in that band. A strip of the module PCB can still be visible immediately beneath the connector. The real print and plug require testing. Oil or liquid can still enter through open connector faces.

## Roof parts and buttons

The open J-hook on the side-SMA lid holds the straight factory heat-shrink sleeve. Slip the sleeve into the open side. The threaded bulkhead and nut carry loads from the external antenna. The separate transverse rib hangs between the jack and module to interrupt a direct drip path. The external lead routes around the end of this rib on C3 and C6. The side FPC cable passes through an open-bottom notch. C6 onboard uses no cable.

The C3 keeper stem projects beneath the edge of the nearest spring. At the crossing the spring underside is z = 29.60 mm and the keeper ends at 28.75 mm. Their vertical separation is 0.85 mm. Subtracting the full 0.40 mm button stop travel leaves 0.45 mm in the rigid CAD screen. The prior head-motion envelope clears the hook by 4.51 mm on C3 and 22.71 mm on C6. Confirm both buttons return freely with the pigtail installed. Print warping, switch heights and flexure response remain open.

## RJ45

On the white-surround side-SMA trial, the larger outside entrance lets the boot approach. Behind it a three-sided inner lip follows the nominal jack body with 0.65 mm clearance on each side and above it. The latch channel stays open underneath. The jack latch retains the cable; the printed lip does not clamp it. The modeled full-boot body clears printed material by 0.50 mm and the guard by 0.41 mm. The Monoprice drawing does not specify maximum boot width or guard travel. Test insertion and finger release on the physical cable and verify installed jack height. Other case configurations have their own CAD profile.

## Flat antenna

The narrow open-USB FPC shell is 34.432 mm wide over a 27.432 mm PCB. The straight side gaps inside are 2.2 mm on the antenna side and 1.2 mm opposite. Another 1 mm inward would center the PCB. At the current antenna height this would overlap the L1 envelope by 0.303 mm.

Raising the side-mounted envelope enough to clear L1 with a 0.35 mm allowance takes 1.80 mm. The antenna top would then be at 29.90 mm, above the 28.50 mm inside roof at x = 32. Its current maximum top is at 28.10 mm. Moving the clips alone cannot provide the missing height.

A horizontal roof trial placed the full 40.3 × 20.2 × 1.8 mm antenna envelope at x = 8.0–48.3, y = 3.5–23.7, z = 26.65–28.45 mm. C6 intersects 32.60 mm³, all at the drip rib in this placement. C3 intersects 148.89 mm³ including the rib and other lid geometry. This sampled placement supports exploring a C6 roof mount with a redesigned rib. It does not establish a common C3/C6 roof design. Retention, moving-button clearances, lead routing and RF performance would require validation.
