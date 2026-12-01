# 3N-G1 RJ45 full-boot fit

The target cable is an ordinary straight-through Monoprice Cat6 24 AWG snagless patch cable with the full molded PVC boot. Product 2114 (3 ft blue) is the reference for a first-print check. The same family drawing lists 2288 (1 ft black). The thinner FLEXboot is a different reference. The appliance-side connection uses the cable for the appliance service interface.

[Monoprice product 2114](https://www.monoprice.com/product?p_id=2114) · [Manufacturer family drawing](https://downloads.monoprice.com/files/specsheets/Cat6_UTP_24AWG_Tech_Drawing_250922.pdf)

The drawing shows a guarded latch and dimensions the cable jacket. It supplies no maximum molded width, guard protrusion, seated guard-to-jack position or release stroke. The numeric screen below is a design allowance. Production variation and operation of the flexible latch require a real plug.

The case reserves straight-in travel to the jack front (x = −0.38 mm in case coordinates) for a 15.0 mm wide boot body and a 9.2 mm wide lower guard. The gauge extends out to x = −40 mm and adds ±0.10 mm in both transverse directions around each working envelope. The resulting checked widths are 15.2 mm and 9.4 mm. Body z is 5.60 to 18.00 mm and guard z is 0.35 to 8.75 mm, including that allowance. This is an intentionally blunt approach gauge with the guard pointing down. The cut opens out toward the cable to leave more room near the latch.

| Closest printed material to inflated gauge | Previous geometry | Revised geometry |
| --- | ---: | ---: |
| Boot body | 0.143 mm | 0.500 mm |
| Latch guard | 0.052 mm | 0.410 mm |

These values are CAD distances; the direct insertion sweep has zero overlap. The outside dimensions and jack location are preserved. Closing the center pocket with a rigid lip would occupy the guard path. In the C3 side-antenna model, the area of electronics visible head-on around the unplugged jack changes from 16.25 to 19.85 mm². The floor return still screens the area behind the PCB. The open connector has no ingress rating.

**First-print check.** Fit an assembled, disconnected board in the closed case. Compare the full-boot cable with the same jack outside the case. Insert straight to a positive click, confirm a light pull retains it, press the boot guard with a fingertip and withdraw normally. Check both cable ends. Reject the case if it stops the plug early, holds the latch depressed or requires a tool to release it. Finger access, molded-boot compliance, print shrinkage and off-axis insertion have not been verified physically.
