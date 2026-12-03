"""Independent checker: the eating arm per frame, rm13's instance vs sl14's (prints only)."""
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import bpy
import render
ses = render.Session("lavachicken", sky="under")
st = ses.result["stage"]
scene = bpy.context.scene
rm, sl = st.cast["farmer_rm"], st.cast["farmer_sl"]
for f in range(958, 969):
    scene.frame_set(f)
    print("%d  rm13 instance arm_r x %.2f   sl14 instance arm_r x %.2f" % (f, rm.arm_r.rotation_euler.x, sl.arm_r.rotation_euler.x))
