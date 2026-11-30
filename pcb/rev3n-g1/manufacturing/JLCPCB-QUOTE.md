# Rev 3N-G1 five-board JLCPCB quote

JLCONE displayed **$77.74 USD for five boards, all five assembled** on November 30, 2026. This is $15.55 per assembled carrier, rounded, before shipping and tax. The prior comparable 3L-C2 draft also showed $77.74. The XIAO modules, case and shipping are separate. No cart addition, checkout, fabrication submission or payment was made. The signed-in draft was left on Quote & Order.

## Quote configuration

JLC recognized four layers at 59.94 × 27.43 mm. The draft uses single boards, 1.6 mm FR-4, 1 oz outer and 0.5 oz inner copper, green soldermask, lead-free HASL and top-only Economic assembly. PCB file confirmation and placement confirmation were included. Automatic placement approval was disabled in the draft. Thirty-two supplier SKUs cover 74 fitted references. All 74 checkboxes were verified selected, all 74 unique references appeared in the corrected placement preview, and the final quote included all 32 SKUs.

| JLCPCB line | Five-board price |
|---|---:|
| PCB | $14.15 |
| Economic PCBA | $63.59 |
| Total before shipping and tax | **$77.74** |

PCB includes $8.00 base, $5.10 surface finish, $1.05 production-file confirmation and $0 via covering. The displayed assembly lines were $8.24 setup, $1.55 stencil, $26.50 components, $18.54 extended components, $1.57 SMT assembly, $0.45 placement confirmation, $3.61 hand solder, $2.21 manual assembly and $0.91 nitrogen reflow. Panel and large-size charges each showed $0. The displayed assembly lines sum to $63.58 at two decimals. The vendor displayed $63.59 for the subtotal. Individual extended fees by SKU were not itemized.

JLC initially matched every reference but left seven unselected. These were C2/C20/C21 (C28323), J5/J6 (C2897370) and U4/U5 (C151607). Selecting the seven produced vendor group quantities of 15, 10 and 12 respectively, including the vendor's component allowance. Verify all 74 again if re-uploading the BOM or CPL. The actual JLC quote used the same 74-part, top-only BOM as the native prototype.

## Files and connector registration

| Input | SHA-256 |
|---|---|
| [CAM](CAM-Rev3N-G1-review.zip) | afe2a3293e980993f3c6ff6f172cd99a427027aa26eb76b9a636ce3abff25a9f |
| [BOM](BOM-Rev3N-G1-review.csv) | 09172c8442ca3b72aaeff8d8d39da0a5d48265b2da44bdae111840be6334d5c0 |
| [Native body-centered CPL](CPL-Rev3N-G1-review.csv) | f942a91f01d430d3d4a4a2f0b15ecec030ab3a112c3cb796334fddd0d249f8e4 |
| [JLC-specific CPL used for the corrected preview](JLC-CPL-Rev3N-G1.csv) | c9bfccff8891849237c11290ef9425a5178f2746bca7f12d4b69d8d3ea27ad3b |

The native CPL produced $77.74 but the preview displayed the RJ45 too far left and the 1×4 header horizontal across its vertical footprint. The JLC-specific CPL changes exactly two fields. J1 MidX increases from 8.645 mm to 15.240 mm to register the supplier's signal-pin-array origin. Its MidY stays −11.3017 mm and rotation stays −90°. J7 keeps its center at (35.375, −17.775) mm and changes rotation from 180° to 90°. The board, CAM, BOM, other 72 placement records and all other fields remain byte-identical. Re-uploading the corrected CPL aligned the J1 housing and vertical J7 body in JLCONE's actual placement preview. Quote & Order again showed **$77.74** after verifying every reference. Use the JLC-specific CPL with this CAM and BOM for the factory review. Keep the native body-centered CPL for CAD interchange.

The previous 3L-C2 supplier registration uses the same two footprints, supplier SKUs and angles. Translating its supplier-derived pin and peg coordinates to the G1 locations gives eight J1 electrical contacts and two pegs matching final G1 CAM within 0.0003 mm, and all four J7 pin centers coincide at Excellon precision. This agreement checks coordinate registration only. It does not predict real hole-fit tolerances. [Per-hole evidence](connector-registration.json)

## Factory confirmation before releasing a first article

- Confirm J1 faces outward at the left edge and both mounting pegs seat. The nominal housing overhang is 0.38 mm. The supplier drawing gives 11.50 mm peg spacing while the footprint has 11.43 mm centers. Check actual peg diameter, compliance, the 3.20 mm mounting holes, tolerance stack and plug-latch accessibility.
- Verify the straight J7 header's pin 1 in its square GND land at (35.375, −21.585) mm. XFCN recommends a 1.02 mm hole for its square pins. G1 uses 1.00 mm nominal. Request finished-hole acceptance. Confirm J5/J6 row registration and the XIAO USB end.
- Seventeen fitted bodies are within 2.5 mm of an edge. Confirm Economic handling, tooling, any charges, and the actual finished stack before authorizing a prototype. The $0 panel fee is a draft price. The factory's production-file review and physical first-article checks remain open.

[EVERCOM drawing](https://chinarj45.com/uploads/20260211/99f6f1d1acfb5da691ec9e117bc8ba1c.pdf) · [XFCN drawing](https://www.lcsc.com/datasheet/C492403.pdf) · [JLC assembly terms](https://jlcpcb.com/help/article/terms-and-conditions-of-jlcpcb-assembly-service)
