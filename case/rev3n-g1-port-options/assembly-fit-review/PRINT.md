# Print one 3N-G1 case

Use the five pre-oriented files for your hardware. **One common base, one module/antenna-specific lid and three clear light guides** make one installed case. The selected lid already includes BOOT and RESET. Magnets drop into the same base after printing. Choose C3 with internal flat antenna or side SMA, or C6 with onboard, internal flat or side SMA antenna. All five lids have a closed USB end.

## Set up a home printer

1. Import the millimetre **print STLs** at 100% scale. Keep the base floor down with the magnet rings facing up. Keep the lid’s outside roof against the bed, with its arms and retainers facing up. The light guides are already oriented on their sides.
2. Use smoky-black PETG for the base, clear/frosted or translucent white PETG for the lid and undyed clear PETG for the guides. A single extruder can run these as separate jobs. FDM layer lines will influence transparency and how much light each guide transmits.
3. Select your printer and its PETG filament preset. The comparison used PrusaSlicer 2.9.7, a 0.4 mm nozzle, 1.75 mm filament, 0.20 mm layers including the first layer, three perimeters and 15% infill. The temperature assumptions for the figures below were 240 °C nozzle and 80 °C bed. Use the sheet, release preparation and temperatures recommended for your filament and printer. [Prusa’s PETG guide](https://help.prusa3d.com/article/petg_2059)
4. Set supports **off** for the base. For the lid choose **snug supports everywhere**, same filament, 0.20 mm top contact distance and a 3 mm brim. For guides choose **snug supports on build plate only**, with the same contact distance and brim. Slice and review the supports in layer preview. Select one guide printing method below. [Prusa’s support settings](https://help.prusa3d.com/article/support-material_1698)

| Print | Support | Filament | Machine time |
|---|---|---:|---:|
| Common base | Off, no brim | 6.96 g | 47m 10s |
| C3 side SMA lid | Everywhere | 14.11 g | 1h 35m 39s |
| C3 flat antenna lid | Everywhere | 14.23 g | 1h 32m 35s |
| C6 side SMA lid | Everywhere | 14.17 g | 1h 35m 21s |
| C6 flat antenna lid | Everywhere | 14.20 g | 1h 32m 56s |
| C6 onboard antenna lid | Everywhere | 14.05 g | 1h 30m 41s |
| D4 WIFI / D5 AUX / D6 BUS separately | Bed only | 0.14 / 0.13 / 0.15 g | 1m 38s / 1m 23s / 1m 33s |
| Optional carrier with all three guides | Bed only | 0.51 g | 5m 17s |

With the separate guides, a complete case totals **21.43–21.61 g and 2h 22m–2h 27m** by summing individual slices. The optional carrier costs about 0.09 g and 43 seconds extra relative to the three separate jobs’ slicer totals. It keeps the three small guides together during handling. Trim them free before installation. Estimates include each selected job’s brim and supports. Heater start, filament changes, printer settings, cleanup and reprints affect elapsed time and cost. These are FDM estimates, not a resin-print quote.

## Why the support settings differ

- The base sliced cleanly with supports off. The layer screen found no disconnected deposited islands. Supports everywhere added 0.45 g and 2m 48s, including the brim, and would require cleanup in the enclosure.
- All five support-free lids produced a slicer stability warning. Both flat-antenna lids generate two isolated extrusion patches at layer height Z = 21.2 mm, about 0.94 and 0.80 mm². In build-plate-only mode, lid support ends by Z = 0.8 mm. With supports everywhere there are support toolpaths directly beneath both patches at Z = 20.8 mm. The supported option adds just 0.44 g versus build-plate-only on either flat-antenna lid. For the side-SMA lids, supports everywhere reach Z = 11.6 mm inside the shell. Preview these supports before printing.
- Without supports, the WIFI and AUX guides begin isolated extrusions at Z = 0.8 and 0.4 mm. The BUS guide drew a low-adhesion/loose-extrusion warning. With bed-only supports, Prusa generated support under the WIFI/AUX islands and issued no stability warning for any of the three.
- Reuse the same base for all module and antenna options. Glue-in magnet rings avoid a printer pause and a second base. Keep the guides separate when installed so each LED has its own optical path.

## First-print checks

Let the parts cool and remove the brim. Peel or clip accessible supports in small sections while supporting the nearby plastic with a finger. Inspect the cable keeper, snap/friction surfaces, button slots and the RJ45 latch recess. Confirm that the buttons travel independently and return freely with the lid off, then repeat on the seated, unpowered module. Check the first-layer edges around the legends and guide holes for spreading or stringing. Dry-fit each clear guide and verify it meets the corresponding LED without pressing on it.

Before gluing magnets, dry-fit the board, confirm the support surfaces seat it without flexing, and inspect the lead/tail clearance. Close the case on the unpowered board, test a full-boot cable for positive latch and easy release, and check the selected antenna lead with the lid fitted. Verify LED separation and the actual finish on the first print. Flexure endurance, long-term temperature tolerance, retention and ingress have not been physically qualified.

The independent island check rasterized actual unsupported G-code on a 0.10 mm grid with an approximate 0.4 mm bead and 0.20 mm previous-layer expansion. It reports connected patches of at least 0.30 mm² that miss the previous layer entirely. It can miss partially anchored bridges and weak overhangs. Support hits are local XY toolpath intersections below an island and do not establish adhesion or removal quality. The print check records all three settings for every STL, with exact source hashes. [Slicer and layer evidence](checks/print-study.json)
