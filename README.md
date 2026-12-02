# ESPHome GE Laundry UART

Local Home Assistant control and monitoring for compatible GE appliances through ESPHome and the appliance's GEA serial bus.

> [!WARNING]
> The appliance uses an 8P8C modular connector that looks like Ethernet, but it is **not Ethernet**. Do not connect it to network equipment.

**Scanned a compact carrier?** Match the revision marked on the PCB and the C3 or C6 marking on the XIAO. Disconnect the appliance lead before attaching USB. The compact boards are on the hardware review branch. Start with the [firmware and service guide](https://github.com/Dr-Crow/esphome-ge-laundry-uart/blob/review/rev3klm-2026-11-28/firmware/shared-rev3c/README.md) or the [enclosure and assembly guide](https://github.com/Dr-Crow/esphome-ge-laundry-uart/blob/review/rev3klm-2026-11-28/case/README.md).

![Assembled Rev 2-era adapter](pcb/rev2.0/images/assembled-board.jpg)

The project began as an effort to integrate a GE washer and dryer with Home Assistant. An ESP32 powered by the appliance communication port reports information such as remaining time and cycle completion through ESPHome. Early work involved researching the GEA2 and GEA3 protocols and the U+ Connect module; later, [GE Appliances](https://github.com/geappliances) and [FirstBuild](https://firstbuild.com/inventions/home-assistant-adapter/) published additional hardware and protocol information. The maintained ESPHome implementation now lives in [mguaylam/esphome-gea](https://github.com/mguaylam/esphome-gea), while this repository provides compatible hardware, reference configurations, manufacturing files, and enclosures.

## Getting started

### I already have a board

For Rev 2.x, follow the [firmware setup guide](firmware/README.md) to choose a GEA2 or GEA3 configuration, flash the board, connect it to Home Assistant, and check the status LEDs. The [Rev 2 enclosure](case/rev2/README.md) includes ready-to-print files.

### I want to review a prototype

Rev 3N-G1 is the compact candidate for an instrumented first article. Rev 3L-C2 and Rev 3K-C2 are fallbacks. Factory handling, populated enclosure fit and powered validation remain open. [Compare current boards, validation records and build files](https://github.com/Dr-Crow/esphome-ge-laundry-uart/blob/review/rev3klm-2026-11-28/pcb/README.md#current-prototype-candidates)

The [Rev 2.2 hardware](pcb/rev2.2/README.md) and [ordering guide](pcb/ORDERING.md) on this branch document the earlier design. Its September 19, 2026 quote was $78.07 for five assembled boards before shipping and tax.

The [Rev 1.x and 2.x PCB index](pcb/README.md) preserves the earlier files on this branch. Hardware contributors should also read the [contribution guide](CONTRIBUTING.md).

## Related projects

- [GE Appliances organization](https://github.com/geappliances)
- [FirstBuild Home Assistant adapter](https://firstbuild.com/inventions/home-assistant-adapter/)
- [puddly/casserole](https://github.com/puddly/casserole)
- [GEMakers/green-bean](https://github.com/GEMakers/green-bean)
- [doitaljosh/gea-interface-board](https://github.com/doitaljosh/gea-interface-board)
- [doitaljosh/ge-appliances-re](https://github.com/doitaljosh/ge-appliances-re)
- [doitaljosh/geabus-documentation](https://github.com/doitaljosh/geabus-documentation)
- [simbaja/gehome](https://github.com/simbaja/gehome)
- [GE Appliances Home Assistant adapter](https://github.com/geappliances/home-assistant-adapter)
- [GE Appliances Home Assistant examples](https://github.com/geappliances/home-assistant-examples)
- [GE Appliances Home Assistant bridge](https://github.com/geappliances/home-assistant-bridge)
