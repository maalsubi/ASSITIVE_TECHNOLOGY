import bpy,json
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[3]
bpy.ops.wm.open_mainfile(filepath=str(R/'blender/tsi-cinematic-storyboard.blend'))
m=bpy.data.objects['Actual TSI REV3 STEP-derived assembly']
r=bpy.data.objects['Sam | anatomical body.rig']
print('MODULE',m.scale[:],m.rotation_euler[:])
for o in m.children: print(o.name,tuple(o.dimensions),tuple(o.location))
print('BONES',[(b.name,tuple(b.head)) for b in r.pose.bones if 'hand_' in b.name or 'finger' in b.name or 'index' in b.name])
print('ACTIONS',[(a.name,a.frame_range[:]) for a in bpy.data.actions])
