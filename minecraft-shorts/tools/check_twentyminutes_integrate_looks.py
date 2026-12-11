"""Independent check of the lead's probe 'looks' (twentyminutes integrate check). Read-only: builds the film and,
for the shots where the probe printed 'worst 0.0 at None', reports per frame why the probe skipped (visible(),
hide_render of each mesh, head forward vs the zombie's eyes, and the angle).

    $BPY -m tools.check_twentyminutes_integrate_looks [shot ...]
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    os.environ["TWENTYMINUTES_STRICT"] = "1"
    import bpy
    from mathutils import Vector
    import render

    ses = render.Session("twentyminutes")
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    shots = {s.name: s for s in ses.film.shots}
    want = argv or ["sq04_hat", "gp14_gap", "gr16_mom", "gr17_twenty", "gr19_ended", "gr21_count", "gp22_step"]
    ze = Vector(C.zombie_eye)
    print("zombie_eye", tuple(round(v, 2) for v in ze))
    print("zombie_looks", [z for z in C.zombie_looks])
    for name in want:
        s = shots[name]
        cast = sorted(st.in_shot.get(name, ()))
        print("\n==", name, s.frame_start, s.frame_end, cast)
        for n in cast:
            if not any(n.startswith(p) for p in ("mom", "baby", "narrator", "cleric", "librarian")):
                continue
            c = st.cast[n]
            obs = c.objects() if callable(getattr(c, "objects", None)) else []
            meshes = [o for o in obs if o.type == "MESH"]
            rows = []
            for f in (s.frame_start, (s.frame_start + s.frame_end) // 2, s.frame_end):
                scene.frame_set(f)
                vis = [o.name for o in meshes if not o.hide_render]
                m = c.head.matrix_world
                fwd = m.to_3x3() @ Vector((0.0, -1.0, 0.0))
                fwd.z = 0.0
                d = ze - m.translation
                d.z = 0.0
                a = math.degrees(fwd.angle(d)) if fwd.length > 1e-6 and d.length > 1e-6 else None
                # the head's own type / parent, for the case where head is not a mesh object
                rows.append("f%d: %d objs %d meshes %d visible; head %s (%s) at (%.2f,%.2f,%.2f) yaw-to-zombie %s"
                            % (f, len(obs), len(meshes), len(vis), c.head.name, c.head.type,
                               m.translation.x, m.translation.y, m.translation.z,
                               "%.1f" % a if a is not None else "n/a"))
            print("  %-14s" % n)
            for r in rows:
                print("      " + r)


if __name__ == "__main__":
    main([a for a in sys.argv[1:]])
