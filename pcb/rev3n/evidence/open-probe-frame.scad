// Dimensions in mm. PCB x is unchanged; case y is 27.432 minus KiCad board y.
// Place the bare carrier on the 7 mm high insulating supports, component side up.
// Two M2.5 nylon screws and nuts; the open centre admits the rear probes.
$fn = 48;
board = [59.944, 27.432];
seat = 7;
holes = [[3.091446, 3.086239], [54.374195, 3.087000]];
difference() {
    union() {
        difference() {
            translate([-3,-3,0]) cube([board.x+6,board.y+6,2.5]);
            translate([0,0,-0.1]) cube([board.x,board.y,2.7]);
        }
        for (h = holes) {
            translate([h.x-2.7,-0.4,0]) cube([5.4,h.y+0.4,2.5]);
            translate([h.x,h.y,0]) cylinder(h=seat,r=2.7);
        }
        for (x = [7,32])
            translate([x,board.y-1,0]) cube([2,2,seat]);
    }
    for (h = holes)
        translate([h.x,h.y,-0.1]) cylinder(h=seat+0.2,d=2.7);
}
