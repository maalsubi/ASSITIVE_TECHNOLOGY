import bpy,json
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[3];out=Path(__file__).resolve().parent
s=bpy.context.scene;s.render.resolution_x=640;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.render.fps=24
ed=s.sequence_editor_create()
files=[Path('/Users/maal/Downloads/WhatsApp Video 2026-11-08 at 14.03.57.mp4'),*Path('/Users/maal/Downloads').glob('Bhaarath Cane Industries*mp4')]
for j,p in enumerate(files):
 strip=ed.strips.new_movie(p.name,str(p),channel=1,frame_start=1)
 print('VIDEO',j,p.name,strip.frame_duration,strip.fps,flush=True)
 for i in range(9):
  s.frame_set(1+int((strip.frame_duration-1)*i/8));s.render.filepath=str(out/f'ref{j}-{i}.jpg');bpy.ops.render.render(write_still=True)
 ed.strips.remove(strip)
bpy.ops.wm.open_mainfile(filepath=str(R/'blender/tsi-cinematic-storyboard.blend'))
r=bpy.data.objects['Sam | anatomical body.rig'];bpy.context.scene.frame_set(10)
for b in r.pose.bones:
 if any(x in b.name for x in ['hand','thumb','index','middle','lowerarm']):print('BONE',b.name,tuple(r.matrix_world@b.head),tuple(r.matrix_world@b.tail),tuple(b.rotation_quaternion),flush=True)
for f in ['tsi-rev3-cad.glb','tsi-watch-cad.glb']:
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False);bpy.ops.import_scene.gltf(filepath=str(R/'client/public/assets'/f))
 for o in bpy.data.objects:
  if o.type=='MESH':print('GEO',f,o.name,'bounds',[(min((o.matrix_world@v.co)[i] for v in o.data.vertices),max((o.matrix_world@v.co)[i] for v in o.data.vertices)) for i in range(3)],[(m.name,tuple(m.diffuse_color)) for m in o.data.materials],flush=True)
