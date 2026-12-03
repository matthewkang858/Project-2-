"""Review probe (motion lens): the climbers' half-block step-ups against the climb cameras, read-only.

    $BPY -m tools.check_legday_review_motion_steps [--sky gold] [--shots cl11_anvil,cl12_legday]

One build. For every frame of each shot: the head's projected y (% of the frame height, 0 = top) of each climber in
the shot, NOW (the root's stepped z: films/legday_climb._on_treads keys a half-block pop in one frame), and as it
would be with the step spread over the game's interpolation of an observed player (SteppedInterpolationHandler:
interpolationSteps = EntityType.updateInterval = 2 ticks for players = 2.4 frames at 24 fps; modelled here as a
trailing 3-sample mean of the root's z, a 2-frame ramp). Prints per frame and the worst frame-to-frame jump of the
head in the frame for both. Edits nothing.
"""
import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--sky", default="gold")
    ap.add_argument("--shots", default="cl11_anvil,cl12_legday")
    a = ap.parse_args(argv)
    import render

    import bpy  # noqa: F401  (puts bpy_extras on the path)
    from bpy_extras.object_utils import world_to_camera_view
    ses = render.Session("legday", sky=a.sky)
    scene, st, C = ses.scene, ses.result["stage"], ses.result["context"]
    T = C.T
    print("resolution", scene.render.resolution_x, scene.render.resolution_y)
    for shot in a.shots.split(","):
        r = T[shot]
        names = sorted(n for n in st.in_shot.get(shot, ()) if n.split("_")[-1].startswith("cl"))
        rows = []
        for f in range(r.frame_start - 2, r.frame_end + 1):
            scene.frame_set(f)
            cam = scene.camera
            row = {"f": f, "cam": cam}
            for n in names:
                c = st.cast[n]
                row[n] = (c.root.matrix_world.translation.z, c.head.matrix_world.translation.copy())
            # project now (camera of this frame)
            for n in names:
                z, h = row[n]
                v = world_to_camera_view(scene, cam, h)
                row[n] = (z, h, 100.0 * (1.0 - v.y))
            rows.append(row)
        print("== %s %d-%d %s" % (shot, r.frame_start, r.frame_end, names))
        for n in names:
            worst_now, worst_smooth, prev_now, prev_sm = 0.0, 0.0, None, None
            line = []
            for i in range(2, len(rows)):
                f = rows[i]["f"]
                scene.frame_set(f)
                cam = scene.camera
                z, h, y_now = rows[i][n]
                zs = (rows[i][n][0] + rows[i - 1][n][0] + rows[i - 2][n][0]) / 3.0
                hs = h.copy()
                hs.z += zs - z
                y_sm = 100.0 * (1.0 - world_to_camera_view(scene, cam, hs).y)
                if prev_now is not None:
                    worst_now = max(worst_now, abs(y_now - prev_now))
                    worst_smooth = max(worst_smooth, abs(y_sm - prev_sm))
                line.append("%d:%.1f/%.1f" % (f, y_now, y_sm))
                prev_now, prev_sm = y_now, y_sm
            print("  %s head y%% now/smoothed: %s" % (n, " ".join(line)))
            print("  %s worst frame-to-frame jump of the head in the frame: now %.1f %% of the height, smoothed %.1f %%"
                  % (n, worst_now, worst_smooth))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
