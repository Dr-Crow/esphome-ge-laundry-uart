# 3N-G1 narrow flat-antenna case with white USB-C surround

This matched base and lid fit study brings the antenna-side wall in by 1.00 mm and moves the lower keeper nearest the power inductor 7.50 mm along that wall. It is a prototype for the C3 or C6, with the internal flat antenna, open USB-C port, full-boot RJ45 entrance and nominal-height button tips. Use the base and lid from this set together. The starting geometry is the full-boot enclosure family at c73dd0c7603d3293604ed0a31a05fdf0fdb4c336. This version incorporates the side-SMA trial’s white USB sill into the narrow FPC lids. The RJ45 opening uses the earlier full-boot FPC geometry.

| Dimension in mm | Previous | Narrow |
| --- | ---: | ---: |
| Exterior length × width × height, excluding guide tips | 67.144 × 35.432 × 31.900 | 67.144 × 34.432 × 31.900 |
| Straight inside wall to nearest PCB edge | 3.200 | 2.200 |
| Maximum antenna envelope to L1 | 1.697 | 0.697 |
| Lower keeper along the wall, x range | 18.0–20.4 | 25.5–27.9 |

The flat radiator and its adhesive/feed allowance occupy a 40.30 × 1.80 × 20.20 mm envelope. The lower keeper wraps around its edge. Simply shifting that keeper inward with the wall intersects the L1 body box by 0.641 mm³. Sliding the keeper past the inductor clears this conflict. The remaining clearance at L1 is governed by the antenna itself. A 2 mm shift of the full assembly on the same datum would put the maximum antenna envelope 0.303 mm into the L1 body box.

## USB-C assembly

The base holds the board. With USB unplugged, lower the white lid vertically onto the base. The entire visible plastic frame at USB-C belongs to the lid. Its lower ledge runs across the opening just ahead of the metal socket nose. It passes in front of the module when lifted. A ledge extending back under the module would catch when lifted. The cable shoulder needs room around the socket; the open port has no ingress rating. Support the attached antenna lead when opening the lid.

The front and sectional renders show the closed and lifted positions for both modules. The 35 mm vertical sweep screened the whole USB-end region against the registered module meshes at three stack heights, with zero modeled contacts. The nominal test plug shoulder clears the lid by 0.3374 mm. Confirm shell flex, print accuracy, plug seating and removal with real hardware. The STL set uses the nominal switch-tip height.

## Checks

- Both native lids and the shared base export as single valid solids and watertight STL meshes. The modeled PCB, socket positions, light guides, printed button axes and three top-loading magnet seats retain their datums.
- The changed lid material clears all 74 fitted carrier body boxes, including C14 at its G1 position, through vertical lid installation. The added base material clears the board edge during insertion. The modeled magnet discs clear the new base. The static lid/base intersection is 0.279 mm³ before and after, at the existing friction features.
- The maximum antenna envelope clears the lid by 0.350 mm and the base by 0.360 mm. The inductor clearance is nominal. The antenna is attached to the removable lid. Support the antenna lead when opening the case.
- The cable model fixes the module connector and moves the antenna feed with the wall. The 82 mm C3 lead needs an earlier descent around an internal lid feature. The cable sweep includes 0.25 mm radial allowance above maximum jacket radius. The 18 modeled routes cover both modules, 78/80/82 mm cable and three module heights spanning ±0.65 mm. See cable-fit.json for route lengths, conservative centerline bend radii and clearance to base, lid, jack and guides. These model the cable in its installed position. Switch tips in the downloadable lids assume the nominal socket height.
- Test a printed pair on the as-built board. Confirm coil clearance with board play, antenna and adhesive thickness, clip grip, lid closure, cable seating and bend shape. Test Wi-Fi performance in the intended mounted position. No physical fit or RF result is available.

## Files

Download **Narrow-FPC-White-USB.zip**. Print one base, the lid for the installed module and the three light guides. The optional magnets drop into the inside rings. The antenna and coax STEP/STL files are assembly references. The carrier PCB is unchanged.

The archive includes the native parent geometry and fitted body data under inputs/, plus the generation and measurement scripts. Use Python 3.12 with cadquery-ocp-novtk 8.0.1.1, NumPy and trimesh. From an extracted copy run build.py, cable.py and mechanical.py in order. For the USB-end sweep compile inputs/slide_mesh.cpp with c++ -O2 -std=c++17 -o slide_mesh inputs/slide_mesh.cpp and run usb_check.py. SHA256SUMS identifies the supplied files. The Atlas diagram shows a local top view with component and antenna envelopes. Its 3D views use the new meshes.
