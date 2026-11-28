# Compact indicator-row enclosures

Each case has three windows on a straight line, with 9.40 mm between centers. From left to right, WIFI is green D4 for Wi-Fi connected, AUX is red D5 for the manually controlled output (off at startup), and BUS is yellow D6 for a GEA connection. The PCB emitters and firmware remain in their original locations and configuration. Each clear guide starts at its matched emitter and ends at the indexed opening in the lid.

Choose one revision folder. Use the common base, one lid for the installed XIAO (C3 or C6), and one each of the three guides from that revision. The ZIP includes the correct base in every folder. Dimensions and coordinates are millimeters. The STEP and STL parts are in assembled orientation. Position each part for printing before slicing.

| Revision | PCB, mm | Closed case, mm |
| --- | --- | --- |
| 3K | 70 × 32 | 77.2 × 40 × 31.9 |
| 3L | 65 × 30 | 72.2 × 38 × 31.9 |
| 3M | 59.944 × 27.432 | 67.144 × 35.432 × 31.9 |

**Finish for the print quote.** Use a colorless, frosted clear/white lid, translucent smoke-black base and three undyed clear guides. Quote JLC3DP Translucent 8001 for the frosted lid, Transparent 8001 with transparent black dye for the base, and Transparent 8001 for the guides. Verify dye density with a sample. Use dark fill in the 0.80 mm-deep engravings if extra contrast is desired. The preview simulates filled legends and lit indicators. STL and STEP files describe the geometry; specify materials and finishes per part. The printed buttons and springs are integral to each lid. JLC lists a 53 °C heat-deflection temperature for 8001. Check temperature at the installed location and exercise the springs in the chosen resin. [Resin data](https://jlc3dp.com/help/article/photosensitive-8001-resin) · [Dye finishes](https://jlc3dp.com/help/article/transparent-resin-color-dyeing-service)

**Assembly.** Insert each guide from underneath with its shoulder against the roof and its indexing tab in the matching recess. Check that its tip points directly to the labeled PCB emitter. The collar limits outward travel; the indexing tab resists rotation. The guides have nominal side clearance for printing and can drop inward when the lid is lifted. Check retention with the lid inverted before using the case. Disconnect the appliance cable before opening the enclosure or using USB.

**CAD checks.** Each lower pickup matches the PCB LED body center within 0.001 mm. All six finished lids and nine guides exported as valid single solids. The STL edge-incidence check found two triangles at every edge of every new print mesh. The assembled guides have zero modeled solid intersection with their lids and positive separation from each other, the base, the modeled module envelope and the C3 antenna and cable reservations. Each case retains its parent's nominal 0.355 mm³ total latch interference. The smallest guide-to-guide gap across the three revisions is 0.903 mm. See each geometry.json for measurements. The first offset row on 3L and 3M touched the C6 button stop; the final row positions clear it.

**First print.** Check label legibility in room light, brightness from front and side, and isolation with only one LED lit at a time. Examine the light guides for supports, scratches and haze. Dry-fit both printed buttons, the guide retention, jack latch, socket stack and antenna routing. Confirm the guides remain over their LEDs as the lid closes. No sample has been printed, factory-accepted or optically tested for this revision.

**Rebuild.** In the combined design checkout, this directory is case/compact-indicator-row. The generators use the parent enclosure STEP files and PCB evidence from Git commit 850ff37c364e505c00028e90944834ece51c7758. Run python3 generate.py 3K (or 3L or 3M) with build123d 0.10.0 and DejaVu Sans Bold installed. Run python3 render.py with the same revision for both previews. The common base is shared with the corresponding PCB revision.
