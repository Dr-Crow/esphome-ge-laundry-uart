# 3N-G1 schematic review

The current-limited, isolated bench prototype is the intended use. The presentation copy uses the 3N-G1 project from commit `042f445254e4df759bd1a116394a033f1e53f997`. [Read the full schematic](3N-G1-schematic-review.pdf) or [download the editable review and evidence](3N-G1-schematic-review.zip). Inside the ZIP, open `review/GEA-Adapter-Rev3N-G1.kicad_pro` in KiCad 9.0.9 with its matching standard libraries to inspect the schematic and PCB. The ZIP includes all project-local symbol, footprint and 3D model dependencies.

## Drawing corrections

The native A2 plot clipped the Rev 3E note at the right border. The debug paragraph crossed the eFuse and test-point circuit. Eight isolated junction dots remained from earlier editing in the upper half of the drawing. Each dot was checked against the full extent of every wire before removal. The updated plot places short headings near the circuits, groups operating instructions in the lower-left area and identifies the prototype in the title block. It also corrects the J7 instruction that implied a series resistor prevents an incorrectly connected transmitter from driving the bus. Connect an isolated 3.3 V receiver at J7, using ground and one RX lead.

Espressif's ESP32-C6-DevKitC-1 sheet 2 labels its regulator, headers, serial and USB circuits by function and keeps pin-specific notes nearby. TI's eFuse evaluation guide devotes pages 5–6 to the schematics and a separate section to test procedures. Both informed the placement of the source-selection warning and signal threshold on this sheet. KiCad distinguishes graphical text from labels that name electrical nets. All original electrical labels, library symbols, pins, wires, and component values were preserved. [Espressif schematic](https://dl.espressif.com/dl/schematics/esp32-c6-devkitc-1-schematics_v1.4.pdf) · [TI EVM guide](https://www.ti.com/lit/ug/slvuc01/slvuc01.pdf) · [KiCad 9 schematic manual](https://docs.kicad.org/9.0/en/eeschema/eeschema.html)

The original Description field named a Yageo capacitor on C2/C20/C21 and RALEC resistors on R18/R21. Quoted manufacturer, MPN and supplier IDs select Samsung CL21B105KBFNNNE (C28323) and UNI-ROYAL 0805W8F2203T5E (C17556). The review copy now describes their electrical specifications in Description and leaves ordering identity in its dedicated fields. Natively exported fitted BOMs containing all six purchasing fields match byte for byte across 74 references. [Samsung C28323](https://jlcpcb.com/partdetail/C28323) · [UNI-ROYAL C17556](https://jlcpcb.com/partdetail/18244-0805W8F2203T5E/C17556)

## Electrical review

| Check | Result and remaining work |
|---|---|
| Revision parity | Fresh KiCad 9.0.9 XML exports for 3K-C2, 3L-C2, 3N-G1 and the review schematic contain the same 100 references, 59 named nets and 232 net-to-pin entries. The references include service, unpopulated and mechanical items. 3N-G1 uses a reduced inner land on TP6. Its reference, exposed face and net agree with the prior designs. |
| Appliance receive threshold | J1 pin 4 feeds U4 pin 3 through 1 kΩ. The 220 kΩ pull-up contributes little when a push-pull driver holds 3.3 V. At a measured 5.00 V U4 supply, this part requires 3.50 V for a guaranteed high. Measure the local supply and actual minimum high and maximum low with the intended cable and both device variants. The same constraint applies to all three revisions. [Diodes 74LVC2G07 data sheet](https://www.diodes.com/datasheet/download/74LVC2G07.pdf) |
| Protected inputs | U9 and U10 outputs share V_INPUT with C31 and C32. The schematic verifies connectivity. Separate local return impedance, the effective capacitance under DC bias, and output undershoot during interruption require separate evidence. R34 and R41 are each 3.3 kΩ, giving 3334 / 3300 = 1.01 A nominal. The 0.60 A copper calculation is a screening load. Verify each input, handoff under load and local OUT transients on an isolated fixture before appliance use. [TPS25947 data sheet](https://www.ti.com/lit/ds/symlink/tps25947.pdf) |
| USB and monitor | D11 and normally closed JP3 feed the module 5 V header. D11 blocks reverse current toward the buck. JP3 leaves the appliance ground and data connected. Physically disconnect the appliance before attaching PC USB. J7 is receive-only with pin 1 ground, pin 2 GEA2, pin 3 GEA3 appliance TX and pin 4 GEA3 module TX upstream of JP4. |
| Return and bypass routing | The recorded 0.125 mm mesh comparison gives 7.45 mV jack-to-module ground drop for 3N-G1 versus 3.45 mV for 3L-C2 at 0.60 A. The recorded nearest U4 100 nF loop is 36.48 mm versus 13.22 mm. Use 3L-C2 as the lower-impedance reference. Check rail minima during radio bursts, logic transitions with the actual harness, and temperature with the lid fitted. [Revision-specific routing evidence](https://github.com/Dr-Crow/esphome-ge-laundry-uart/tree/042f445254e4df759bd1a116394a033f1e53f997/pcb/rev3n-g1/evidence) |

## Verification

The reviewed copy exported a PDF, passed native ERC and PCB DRC with schematic parity, and reproduced the G1 fitted procurement fields and complete pin-to-net membership. The PCB SHA-256 is `a1bb0570646b908ea9877855ae0d6007b64c9872360b556605383c639171f6bf`. The plot and connectivity checks cover the presentation cleanup. Factory review, physical fit and electrical testing remain open.


From the ZIP root, repeat the native checks with KiCad 9 standard libraries installed. Set `cli` to the KiCad executable if it is outside your shell path.

```sh
cli=kicad-cli
project=review/GEA-Adapter-Rev3N-G1
"$cli" sch erc --exit-code-violations "$project.kicad_sch"
"$cli" pcb drc --schematic-parity --exit-code-violations "$project.kicad_pcb"
"$cli" sch export netlist --format kicadxml -o review.xml "$project.kicad_sch"
"$cli" sch export pdf -o review.pdf "$project.kicad_sch"
fields=Reference,Value,Footprint,Manufacturer,MPN,LCSC
"$cli" sch export bom --exclude-dnp --fields "$fields" --labels "$fields" -o fitted.csv "$project.kicad_sch"
cmp fitted.csv evidence/original-fitted-BOM.csv
```
