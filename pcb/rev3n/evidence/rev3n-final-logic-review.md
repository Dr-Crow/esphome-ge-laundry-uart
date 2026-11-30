# Circuit and return-path review

Board SHA-256 `8e3b9a4e043446e6ad1a2b15b1e572fd0d9dcf400ecf4912eb25e60f47b80b73`. The 65 × 30 mm 3L-C2 comparison board is `465a4a431f86434131f554992dfb1a632a7a45e31480ce5f4911c652bb5828be`.

The exact-outline board merits an instrumented prototype after fabrication and safe bring-up gates are agreed. Keep 3L-C2 as the electrical reference. The smaller route preserves all logic and protection functions in the netlist. Two local buffer bypass paths are longer, both inner layers carry substantial signal copper, and the current-carrying service-link path crosses an inner layer.

## Local 100 nF loops

| Device | 3L-C2 nearest 100 nF / loop mm | Exact size nearest 100 nF / loop mm | Exact size supply mm / transitions | Exact size GND mm / transitions |
|---|---:|---:|---:|---:|
| U4 | C12 / 13.2 | C7 / 36.7 | 25.7 / 3 | 7.8 / 0 |
| U5 | C4 / 19.9 | C6 / 32.0 | 10.5 / 0 | 18.9 / 3 |
| U11 | C1 / 63.6 | C1 / 40.3 | 22.9 / 2 | 13.7 / 2 |

For every 100 nF capacitor connected to the device supply and GND, the measurement follows the shortest paths through actual pads, tracks and filled zones from pin 5 to the supply land and from pin 2 to the ground land. The two right columns report planar distances between pad centers. The loop sum adds modeled vertical distances at plated transitions. A 0.035 mm grid uses octilinear paths and assumes layer elevations of 0, 0.22, 1.32 and 1.60 mm. Pad centers inside a plated hole represent access to the barrel. Actual high-frequency return current, package and capacitor parasitics, and cable common-mode currents require measurement. U11 is the connector-side rail-clamp array. Its local clamp and GND paths matter during a transient. Physical nearest-neighbor placement alone does not identify the best routed capacitor.

## Main current and return

* The existing U9/U10 output-to-C31/C32 bypass runs remain front-only at approximately 2.93/2.70 mm. The C21 input branch reaches U10.5 in 7.28 mm on front copper versus 15.39 mm with three layer transitions on 3L-C2.
* D11.1 to the JP3.1 service-link land measures 14.10 mm in-plane with 2 plated transitions, versus 5.76 mm and 0 on 3L-C2. A transition at a plated terminal contributes to that count. The separate power report gives load-path voltage-drop sensitivity. Add the D11 semiconductor drop and any service-link resistance to obtain a physical supply budget. The final widened run was independently screened as a two-dimensional sheet using equipotential contacts at the D11 via and JP3 plated terminal. Compared with the same centerline at 0.50 mm uniform width, 0.025 and 0.016 mm meshes gave 7.11–7.23 mΩ reduction at 15.2 µm inner copper, or 3.54–3.60 mΩ at 30.48 µm. Corresponding savings at 0.60 A are about 4.3 mV and 2.1 mV. The general network solver can overstate the gain on short overlapping taper sections. Use the sheet-model difference as the widening estimate.
* The compact board has 38 dedicated GND vias, versus 43 on the reference. Filled GND covers 47.8% of the In1 outline area and 48.6% of In2, versus 74.6% and 49.7%. Non-ground trace length on those inner layers is 518/514 mm, versus 100/506 mm. Both compact-board pours share layers with signal traces. Connected area alone cannot establish a low-inductance return.
* Apply a branch current matching its function. Raw eFuse current, 5 V XIAO input current and 3.3 V logic current differ across the regulator and on-module conversion. A capacitor lead carries transient charging current and a pull-up draws milliamperes or less in steady operation. The 0.60 A screening case and nominal 1.01 A input limit describe envelope checks. Loading each logic branch with 1.01 A would misrepresent the operating board.
* Compare local connector and XIAO ground voltages during transmit edges and load steps, including the nearby bulk-cap and 100 nF returns. Check switch-node ringing, eFuse handoff/fault response and rail minima at the module at both source extremes against the reference assembly. Exact copper thickness, plated-barrel dimensions, ambient and enclosure temperature affect the margin.

## GEA threshold and safe bring-up

J1.4 (GEA_FullTx) feeds the 5 V U4.3 input through R25 (1 kΩ). R21 (220 kΩ) weakly pulls the input high. For the fitted Diodes 74LVC2G07W6-7 at 4.5–5.5 V, the specified minimum VIH is 0.7 × VCC. A 5.00 V local rail therefore requires 3.50 V high. If the appliance actively drives 3.30 V with low source impedance, the ideal divider adds only about 8 mV at U4.3. That particular remote level falls below the specified guaranteed-high threshold. Measure the actual source waveform, U4 pin voltage, U4 rail, low level and transition slew on the supported appliance/harness configurations. 3L-C2 has the same receiving topology. [Diodes Incorporated 74LVC2G07, pp. 2–3](https://www.diodes.com/datasheet/download/74LVC2G07.pdf)

Exercise USB-only and appliance-only power configurations separately. On an isolated, current-limited appliance-interface simulator, verify priority, either-input operation, USB-path reverse isolation and serial operation with both XIAO variants before any appliance evaluation. Keep a live appliance electrically separated from PC/earth-referenced instrumentation. Physical load, thermal, compatibility, immunity and factory checks remain open.
