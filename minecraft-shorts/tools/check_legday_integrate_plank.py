"""Probe (integration check): tp13 with the twelfth plank already in front of the unplaced twelfth piston (the story's
fallback: "show the twelfth piston already carrying its plank; he only places the green-faced piston behind it"), in
memory only: C.row.blocks[11].show(560, True). Prints the plank's position per frame and renders stills
out/test/check_legday_integrate_plank_<f>.png (540x960, 16 samples).
    $BPY -m tools.check_legday_integrate_plank 566 584 590
"""
import os
import sys


def main(argv):
    import bpy
    import render
    ses = render.Session("legday", sky="gold")
    C = ses.result["context"]
    pl = C.row.blocks[11]
    pl.show(560, True)
    ob = pl.object
    sc = bpy.context.scene
    for f in (560, 575, 580, 581, 582, 583, 584, 590, 606):
        sc.frame_set(f)
        print("[plank] f %d at %s hidden %s" % (f, tuple(round(v, 2) for v in ob.matrix_world.translation),
                                                 ob.hide_render))
    ses.configure((540, 960), 16, 2, True)
    for f in [int(v) for v in argv]:
        path = os.path.join("out", "test", "check_legday_integrate_plank_%d.png" % f)
        ses.render_frame(f, path)
        print("[plank]", f, path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
