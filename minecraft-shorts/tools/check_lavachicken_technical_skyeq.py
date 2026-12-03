"""Independent checker: dump the sky-independent parts of a build (prints a hash per key)."""
import sys, os, json, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import bpy
import render
sky = sys.argv[1]
ses = render.Session("lavachicken", sky=sky)
st = ses.result["stage"]
out = {"captions": ses.result["captions"], "fades": st.fades,
       "shots": [(s.name, s.frame_start, s.frame_end) for s in ses.film.shots],
       "in_shot": {k: sorted(v) for k, v in st.in_shot.items()},
       "sky_marks": [list(m) if isinstance(m, (list, tuple)) else str(m) for m in getattr(st, "sky_marks", [])]}
# keyed values of every animated object at sample frames (anything that depends on the sky would differ)
scene = bpy.context.scene
cams = {}
for f in (1, 168, 300, 500, 750, 950, 1100, 1300):
    scene.frame_set(f)
    cams[f] = [(o.name, [round(v, 4) for v in o.matrix_world.translation]) for o in sorted(bpy.data.objects, key=lambda o: o.name)
               if o.animation_data is not None and o.type in ("CAMERA", "EMPTY", "ARMATURE") ][:4000]
out["anim"] = cams
for k, v in out.items():
    print(sky, k, hashlib.md5(json.dumps(v, default=str, sort_keys=True).encode()).hexdigest())
