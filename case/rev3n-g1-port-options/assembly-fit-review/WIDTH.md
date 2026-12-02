# Enclosure width and flat antenna

Keep the common base at 33.682 mm wide. The two board edges each have 1.20 mm of air to the straight inner wall at PCB height. The antenna-side outside face is 3.25 mm beyond the board edge and the opposite face is 3.00 mm beyond it. Moving the magnet gave it 0.95 mm of clear floor between its ring and the wall. The larger space in the exploded perspective view is mostly above or below the PCB.

The internal antenna reservation is 40.30 × 20.20 × 1.80 mm. On the side, its lower edge is at 7.90 mm and its upper edge is at 28.10 mm. The ceiling leaves about 0.35 mm; the inductor body envelope reaches 9.35 mm. At the existing lengthwise position, lifting the antenna enough to pass over the inductor would require at least 1.45 mm before adding any manufacturing clearance. A trial moving the antenna 0.50 mm inward and 0.30 mm up intersected L1 by 0.602 mm³. Moving it 0.25 mm inward and 0.30 mm up left 0.147 mm to L1 and 0.05 mm to the roof. Both trials allow the existing retainers to move with the antenna. The small residual gaps leave little room for print or assembly variation.

For the roof trial, the antenna lay lengthwise at a registered height of 26.60–28.40 mm. A 0.25 mm translation grid covered 3,720 positions on each lid. The scan used the registered shell and the three optical guide bodies. It also ran an optimistic pass that ignored the existing antenna-side clip region.

- **C3.** None of the sampled positions cleared. Even at the position with the least projected overlap in the intact lid, the antenna crossed the printed BOOT and RESET structures by 33.88 mm³ each. This is a bounded study at one height and orientation. Offset button linkages or a different qualified antenna could change the result.
- **C6.** 118 sampled positions cleared the stationary shell and the three optical guides. The best sampled lateral margin to obstacles and the enclosure boundary was 0.15 mm. A C6 roof variant needs a mounting surface clear of both flexures, adhesive thickness and tolerance, a routed coax with a suitable bend radius, lid opening travel and RF verification on a steel appliance. Retaining the two module choices on one common base leaves the C3 side antenna as the width constraint.

Shaving 0.25 mm from the antenna-side outside face alone would reduce total width by 0.74% and thin the 1.35 mm lower sidewall to 1.10 mm. The current flat mounting face and wall thickness are preferable for the first print. A shorter or narrower FPC, revised control placement, or a taller shell could support another width study.

The dimensions and intersections come from CAD. Print fit, RF range, cable durability and mounting adhesive still require hardware. [Geometry inputs and measured results](checks/antenna-width.json).
