# Rounded compact enclosure option

Use one common base, the lid marked for the installed XIAO, and the three clear guides from the same revision folder. The CAD and print files use millimeters in the assembled coordinate frame. These models are a prototype styling option for 3K, 3L and 3M.

The 3 mm plan-view radius follows the earlier flush-end enclosure. A 0.85 mm roll softens the roof perimeter and base underside. The walls retain the compact case's vertical profile. Each base and lid retains its original overall dimensions. The 1.8 mm straight wall has about 1.30 mm of nominal material across the diagonal at an original square inside corner. The LED pickups, 9.4 mm window spacing, printed switches and antenna features come from the indicator-row case.

Specify a frosted clear/white lid, smoke-black translucent base, and undyed clear guides. The renders illustrate the geometry, dark-filled engraving and lit indicators. Actual transparency, tint and LED bleed depend on the print and finish.

**USB service.** Unplug the appliance cable, lift the lid, then connect USB to the XIAO. Disconnect USB before reconnecting the appliance. The end wall covers the port during closed-case use. The board's interface protection can feed the module supply from powered signal lines even with JP3 open. Simultaneous connection is unsupported.

With build123d 0.10.0, run `python3 round_case.py /path/to/unpacked-indicator-row-cases 3M` to rebuild the rounded solids, substituting 3K or 3L for the other sizes. The parent geometry is the compact indicator-row package at Git commit f75cafc4f2a080395881cab90cb3de11d96594ab. The guide files are taken directly from the parent package.

Each printed shell is a single valid solid. See each checks.json for the nominal closure and guide intersection results. Physical corner strength, resin fit, guide retention and button travel require a first print.
