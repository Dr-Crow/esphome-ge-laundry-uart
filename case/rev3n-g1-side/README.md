# 3N-G1 upper-case side antenna and close-fitting ports

The external antenna mounts halfway along the frosted white side of the lid. The printed white panel carries the SMA connector and locks to the upper shell. USB-C and the appliance jack stay at opposite ends. The plug clearances are hidden behind trim and internal baffles wherever the module height, cable shoulder and release latch permit.

[Inspect C3 on the private Atlas](https://ge-appliance-board-atlas.foamy-betta-0093.chatgpt.site/explorer/#case-rev3ng1-c3-side) · [Inspect C6](https://ge-appliance-board-atlas.foamy-betta-0093.chatgpt.site/explorer/#case-rev3ng1-c6-side)

[Download the complete STEP and STL set](GE-3N-G1-side-SMA-review.zip) · [C3 views](c3-side-SMA.png) · [C6 views](c6-side-SMA.png)

## Print selection

| Parts for one enclosure | Finish and purpose |
|---|---|
| One base | Smoky black lower shell |
| One matching C3 **or** C6 lid, one upper SMA cassette and one quarter-turn key | Print the three in the same frosted clear/white finish. The cassette carries the antenna and the key secures it. |
| One sleeve saddle | Dark opaque. It supports the stiff antenna sleeve and screens the view past the jack. |
| One C3 or C6 USB port shutter matching the lid | Opaque pale/white to blend with the lid. It follows the fitted daughterboard height and hides the module edge. |
| One each of D4-WIFI, D5-AUX and D6-BUS | Undyed clear light guides for the three aligned indicators |

The review ZIP includes the editable FreeCAD generators and rebuild instructions in `source/`. Choose the `print/` STL files for a physical prototype or the matching `cad/` STEP files for mechanical review. All native parts share assembled coordinates and use millimetres. The service position of the key and the antennas in `reference/` are for viewing. One key moves between the marked RUN and PARK positions. C3 and C6 each need their own lid. Both use the same lower case and side-panel hardware.

The printed shell and its RUN key measure 67.144 × 40.332 × 31.9 mm. The fitted SMA increases the width to 43.582–44.182 mm before attaching the whip.

## Assembly and service

Use the Taoglas CAB.G11 U.FL-to-standard-SMA-female pigtail and an appropriate 2.4 GHz standard SMA-male antenna. Match the barrel flat to the white cassette and support the metal fitting when tightening. Dress the cable as pictured for the installed XIAO and keep its sleeved section straight. With the C6 set the project firmware substitution `c6_external_antenna: true`. [Supplier cable and hardware](https://www.taoglas.com/product/cab-g11-i-pex-mhf-i-u-fl-to-100mm-1-13mm-coax-black-cable-smafbulkhead-straight-with-o-ring/)

Seat the white key in RUN for normal use. Before opening the enclosure, disconnect power and cables, support the antenna panel and transfer the key to PARK. Keep one finger on the panel during the lift. The printed key allows up to about 1 mm of take-up across its two slots. Supporting the panel keeps that movement off the miniature radio connector. Return the key to RUN after reassembly. Disconnect the appliance cable and any external debug supply before attaching a PC by USB. Follow the [mechanical assembly notes in the review ZIP](GE-3N-G1-side-SMA-review.zip) for insertion and removal.

## Port faces

The USB shoulder can enter the outer recess and reach the metal socket. A pale, opaque insert inside the recess masks the module edge. The C6 uses a lower insert and a shade built into the lid. The shade surrounds the fixed button stops and leaves the moving buttons clear. At the other end a shield behind the RJ45 hides electronics above the jack. The floor recess still admits a snagless boot and gives its release tab room to move. Check both real cable heads and remove the appliance lead before testing host USB. There is no environmental sealing claim.

Looking straight into the ports at nominal module height, the projected circuit board area visible around USB-C drops from 24.58 to 3.77 mm² on C3 and from 26.15 to 4.58 mm² on C6. At the appliance jack it drops from 70.27 and 71.04 mm² respectively to 18.48 mm² on both cases. At the jack the remaining view is mainly through the latch path. At USB-C the controlled clearance also gives a partial view of the internal lead, particularly on C6. The Atlas highlights that lead in blue for inspection. These are CAD measurements. The standard print has small visible working clearances. The supplied end views show the actual geometry. For a first print where the laminate edge beneath the jack is distracting, the optional black edging study includes a full-size template. It needs a separate adhesion and removal test. All standard renders and standard measurements use the printed parts alone. [How the visibility check works](GE-3N-G1-side-SMA-review.zip) · [Optional edge sample](GE-3N-G1-side-SMA-review.zip)

## First-article checks

The `coupons/` folder contains two antenna lock cutaways, two RJ45 end pieces, one USB base end and separate C3 and C6 USB lid ends. Print the mating pieces in the intended finish and try your cables before buying complete cases. On each module verify the USB plug seats fully, the RJ45 boot clicks and releases, the two printed buttons return, the guides align and the lid lifts without disturbing the coax. Check antenna torque and radio range in the intended installed position near the appliance. Print shrinkage, hardware tolerances, finish, RF and long-term spring life require physical samples. [3N-G1 board concerns and five-board quote](BOARD-REVIEW.md) · [Earlier enclosure options](https://github.com/Dr-Crow/esphome-ge-laundry-uart/tree/f38f94cb06475664713c0ba7486d475deff526b8/case/rev3n)
