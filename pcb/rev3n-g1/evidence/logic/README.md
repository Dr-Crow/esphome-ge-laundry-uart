# Logic bypass and 3.3 V feed

The candidate moves the existing 100 nF C14 to the XIAO socket area and reconnects it with two short +3V3 traces, two plated barrels and a local ground connection. This reduces the best routed U5 bypass loop by 5.40 mm and the modeled resistance from XIAO 3.3 V to C14 by 77.3% relative to Rev 3N. The larger Rev 3L-C2 retains shorter U4 and U5 100 nF loops. The frozen native inputs identify each result.

| Native input | Board SHA-256 |
|---|---|
| Candidate electrical freeze | `72ac0f9d078320a41cc8224ec32f8ff8deb407a82a6a840d2ffbdc876b302ed6` |
| Rev 3N | `8e3b9a4e043446e6ad1a2b15b1e572fd0d9dcf400ecf4912eb25e60f47b80b73` |
| Rev 3L-C2 | `465a4a431f86434131f554992dfb1a632a7a45e31480ce5f4911c652bb5828be` |

## Closest 100 nF by routed loop

Each entry includes the supply path from pin 5 and the return from pin 2. Distances include travel through plated connections.

| Device | 3L-C2 best, mm | 3N best, mm | Candidate best, mm | Candidate supply / return, mm | Supply / return plated locations |
|---|---|---|---|---|---|
| U4 | C12, 13.22 | C7, 36.65 | C7, 36.48 | 28.71 / 7.77 | 3 / 0 |
| U5 | C4, 19.93 | C6, 32.00 | C14, 26.60 | 14.63 / 11.97 | 2 / 2 |
| U11 | C1, 63.61 | C1, 40.33 | C1, 40.33 | 26.15 / 14.18 | 2 / 2 |

For the same C14 capacitor, the U5 loop is 95.00 mm on 3N and 101.59 mm on 3L-C2. The 10 µF C13 and 1 µF C2 still have separate U5 loops of 14.68 and 17.57 mm on both compact boards. Rev 3N and the candidate also have the same 2.84 and 4.58 mΩ positive-branch models to those capacitors. Their different capacitance, mounting parasitics and DC bias response matter during fast edges.

The evaluated U4 bypass-capacitor relocation competed for the same site as C14. The screen found no second compatible site nearby while preserving the connector, module, RF, factory-handling and probe clearances. U4's 36.48 mm path remains 2.76 times the Rev 3L-C2 reference.

## Feed and bypass resistance

The matched track-network model uses 35 µm outer copper, 20 µm barrel walls and inner copper at the indicated thickness. Values are mΩ for the named pair. Capacitor branches carry transient charging current. The eFuse current limit does not describe their steady load.

| Copper path | 3L-C2, 15.2 / 30.48 µm | 3N, 15.2 / 30.48 µm | Candidate, 15.2 / 30.48 µm |
|---|---:|---:|---:|
| J6.5 → C14.2 | 55.944 / 48.926 | 178.085 / 103.392 | 40.395 / 32.845 |
| J6.5 → U5.5 | 46.992 / 40.205 | 20.528 / 12.977 | 20.528 / 12.977 |
| J6.5 → C13.1 | 2.071 / 2.071 | 17.686 / 10.136 | 17.686 / 10.136 |
| J6.5 → C2.1 | 27.380 / 20.593 | 15.944 / 8.394 | 15.944 / 8.394 |
| U5.5 → C14.2 | 102.936 / 89.132 | 198.613 / 116.369 | 23.116 / 23.116 |
| U5.5 → C13.1 | 44.921 / 38.134 | 2.841 / 2.841 | 2.841 / 2.841 |
| U4.5 → C7.1 | 67.495 / 64.709 | 40.721 / 25.247 | 37.371 / 23.312 |

J6.5 to C14.2 measures 23.90 mm including barrel travel, versus 66.09 mm on 3N and 31.02 mm on 3L-C2. Rev 3L-C2 still has the lowest resistance to the nearby C13 bulk capacitor. Test supply noise at the U4/U5 pins and the remote appliance logic levels on an isolated simulator with the chosen XIAO. A DC resistance and a shortest copper path cannot predict effective capacitance, high-frequency inductance, ground bounce or cable-transient susceptibility.

## Local ground returns

The 0.125 mm filled-copper and barrel mesh below uses the 15.2 µm inner assumption. Values are mΩ for the same ground-pad pair on each board. Signals, stitches and power width changes in the integrated candidate all influence the result.

| Ground pad pair | 3N | Candidate |
|---|---:|---:|
| U5.2 → C14.1 | 25.639 | 7.434 |
| U5.2 → C13.2 | 5.850 | 6.811 |
| U5.2 → C2.2 | 6.699 | 7.473 |
| J6.6 → U5.2 | 6.314 | 7.491 |
| U4.2 → C7.2 | 4.329 | 4.403 |

The isolated C14 substitution on the repaired north-route control reduced U5-to-C14 ground resistance from 25.646 to 7.778 mΩ. Return resistance rose 0.836 mΩ at C13 and 0.646 mΩ at C2. J1.8 to J6.6 rose 0.409 mΩ on that control. The two source hashes are `3501f2193adbcdf8ee55863df80680210c862c480c52d3ac6d1a2323a6c2d443` before and `62cdd16292eae4f6a625649c68dd3df2d7e8adfa2eaaadeb3555799241ffc633` after. The `isolated-C14` evidence records the single-component geometry change, ground model and zero-finding native DRC. Local heat spreading, assembly yield and hardware transient margins require physical tests.

## Physical change

C14 keeps its 0603 footprint, value and net assignments. The new front-side CPL datum is X 56.28 mm, Y −6.05 mm, rotation −90°, replacing X 40.93 mm, Y −7.58 mm, rotation 180°. New GND and +3V3 via centers in native board coordinates are (55.40, 4.96) and (58.96, 6.84) mm. Each uses a 0.52 mm outer pad and 0.30 mm bore. The +3V3 connection uses 2.68 mm of front copper and 4.73 mm of back copper at 0.22 mm width. Its old feed lost 4.46 mm of In1 copper, 0.405 mm of front copper and a +3V3 via. The new C14 ground land has a 1.01 mm front connection to its via. The isolated C14 change adds one drilled hole to the board total. Placement review measured 8.065 mm below the closest module solid at minimum stack, 3.214 mm from the board edge and 14.353 mm from the C6 RF reservation.

## Measurement and reproduction

The copper-path calculation samples actual native pad shapes, tracks, plated holes and filled pours on a 0.035 mm grid. It measures shortest octilinear paths between pad centers at layer depths 0, 0.22, 1.32 and 1.60 mm. Consecutive layer transitions at one barrel count as one plated location. The three `*-copper-paths.csv` files include every 100 nF capacitor fitted on each rail. The `dc` directories contain the exported copper and matched rail calculations. The grid resolution, thermal spokes, pad contact model, finished copper and as-built barrel dimensions limit accuracy.

Read-only board export and geometry measurements used KiCad pcbnew 9.0.2. Native project DRC used KiCad 9.0.9. The models use Python, NumPy, SciPy, Pillow, Shapely 2.1.2 and NetworkX 3.4.2. Build the path walker inside the model directory with `g++ -std=c++17 -O3 -shared -fPIC path.cpp -o path.so`. Run `exact-loops.py BOARD OUT.csv` using the Python interpreter with pcbnew, then `export.py BOARD OUT/rail-geometry.json` and `rail-audit.py OUT`. Run `capreturn.py BOARD .125 OUT/ground.csv` for the same filled-ground sensitivity with 15.2 µm inner copper. Set OPENBLAS_NUM_THREADS to 1 during the sparse solve. Replication requires the correct frozen board and its matching native project.
