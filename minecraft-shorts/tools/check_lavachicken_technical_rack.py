"""Independent checker: when do the stubs' rack focuses land, against the words they are meant for (prints only)."""
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import bpy
import render
ses = render.Session("lavachicken", sky=sys.argv[1])
scene = bpy.context.scene
shots = {s.name: s for s in ses.film.shots}
for name, frames in (("fa02_barn", range(55, 80, 2)), ("ga09_touch", range(612, 643, 2)), ("rm16_name", range(1064, 1090, 2))):
    if name not in shots or ses.result["stage"].sky_at(shots[name].frame_start) != sys.argv[1]:
        continue
    cam = shots[name].camera
    row = []
    for f in frames:
        scene.frame_set(f)
        fo = cam.data.dof.focus_object
        d = (fo.matrix_world.translation - cam.matrix_world.translation).length if fo else cam.data.dof.focus_distance
        row.append("%d:%.2f" % (f, d))
    print(name, " ".join(row))
