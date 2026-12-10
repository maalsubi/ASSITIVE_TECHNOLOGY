"""Isolated approval prototype. Original meshes and website are never written."""
import bpy, math, os, json, hashlib
from pathlib import Path
from mathutils import Vector, Matrix, Quaternion
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'blender/tsi-cinematic-storyboard.blend'))
s=bpy.context.scene
for o in list(bpy.data.objects):
 if o.type not in ('ARMATURE','MESH','LIGHT','CAMERA') or any(x in o.name for x in ('watch enclosure','watch cover','woven strap','alert path','obstacle','STEP solid','Actual TSI','Illustrative walking')):
  if o.type not in ('LIGHT','CAMERA','ARMATURE'):bpy.data.objects.remove(o,do_unlink=True)
for o in bpy.data.objects:
 if o.type=='MESH':o.hide_render=False
rig=bpy.data.objects['Sam | anatomical body.rig'];cam=s.camera

def mat(name,c,metal=0,rough=.5,texture=False):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True;n=m.node_tree.nodes;bs=n.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*c,1);bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
 if texture:
  tex=n.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=480;tex.inputs['Detail'].default_value=2
  bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.25;bump.inputs['Distance'].default_value=.0005;m.node_tree.links.new(tex.outputs['Fac'],bump.inputs['Height']);m.node_tree.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
 return m
black=mat('Photo reference / black textured polymer',(.018,.023,.027),.08,.42,True)
red=mat('Photo reference / TSI red',(.58,.008,.014),.05,.4,True)
cloth=mat('Photo reference / woven graphite',(.025,.03,.035),0,.85,True)
orange=mat('Photo reference / orange fabric',(.9,.19,.008),0,.85,True)
metal=mat('Shaft / satin silver',(.6,.62,.65),.65,.28)

def cad(file,name):
 before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=str(ROOT/'client/public/assets'/file));meshes=[o for o in set(bpy.data.objects)-before if o.type=='MESH'];g=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(g)
 for o in meshes:
  o.parent=g
  if 'shell' in o.name or 'enclosure' in o.name or o.name.endswith(('310','311')):o.data.materials.clear();o.data.materials.append(black)
  elif o.name.endswith('313'):o.data.materials.clear();o.data.materials.append(red)
 g.scale=(.1,)*3;return g,meshes
module,mm=cad('tsi-rev3-cad.glb','STEP-derived module / RIGHT hand')
watch,wm=cad('tsi-watch-cad.glb','ONE STEP-derived watch / LEFT wrist')
def box(name,loc,size,m,bevel=0,parent=None):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=size;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
 if bevel:mod=o.modifiers.new('Soft edges','BEVEL');mod.width=bevel;mod.segments=3;o.modifiers.new('Normals','WEIGHTED_NORMAL')
 o.parent=parent;return o
# These are photographic reconstruction pieces, not claimed to occur in the STEP file.
cover=box('PHOTO reconstruction / red face panel',(0,.01,.086),(.4,.33,.015),red,.035,watch)
for x in (-.164,.164):
 for y in (-.119,.139):
  bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.012,depth=.002,location=(x,y,.094));o=bpy.context.object;o.name='PHOTO reconstruction / cover fixing recess';o.parent=watch;o.data.materials.append(black)
# Closed woven band around wrist. Ring is in local XZ plane, width along wrist axis Y.
verts=[];faces=[];N=80
for i in range(N):
 t=2*math.pi*i/N
 for dr,y in ((-.012,-.10),(-.012,.10),(.012,-.10),(.012,.10)):
  verts.append(((.46+dr)*math.cos(t),y,-.52+(.52+dr)*math.sin(t)))
for i in range(N):
 a=4*i;b=4*((i+1)%N)
 for j,k in ((0,1),(2,3),(0,2),(1,3)):faces.append((a+j,b+j,b+k,a+k))
me=bpy.data.meshes.new('Photo band mesh');me.from_pydata(verts,[],faces);me.update();band=bpy.data.objects.new('PHOTO reconstruction / single woven wrist band',me);bpy.context.collection.objects.link(band);band.parent=watch;me.materials.append(cloth)
box('PHOTO reconstruction / orange fabric tab',(.455,0,-.43),(.035,.20,.14),orange,.008,watch)
for x in (-.29,.29):box('PHOTO reconstruction / band attachment',(x,0,-.085),(.13,.20,.04),cloth,.005,watch)
# Exact analytic cylinder from source STEP #16928; source export centered about this bounding box midpoint.
source_center=Vector((71.5854148865,-26.1595153809,15.5500255823))
aperture=(Vector((-16.3457575002,-73.1050359887,15))-source_center)*.01
axis=Vector((2**-.5,2**-.5,0));normal=Vector((0,0,1));perp=axis.cross(normal)
source_basis=Matrix((perp,axis,normal)).transposed()
# Product plane faces the camera, existing 45-degree mounting axis points down/up along shaft.
world_basis=Matrix((Vector((1,0,0)),Vector((0,0,1)),Vector((0,-1,0)))).transposed()
rotation=world_basis@source_basis.transposed()
module.rotation_euler=rotation.to_euler()
# Grip chosen on the broad handle, not the aperture itself. Provisional ergonomic placement.
grip_local=Vector((.40,.31,0))
bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=.0118,depth=1);shaft=bpy.context.object;shaft.name='Shaft / coaxial with STEP 24mm aperture';shaft.data.materials.append(metal)
# Quiet pedestrian environment, locally authored.
stone=mat('Warm walkway',(.42,.43,.41),0,.85);wall=mat('Plaster',(.65,.66,.62),0,.88);line=mat('Paver joint',(.22,.24,.22),0,.9)
for o in bpy.data.objects:
 if o.name=='Ground':o.data.materials.clear();o.data.materials.append(stone)
box('Pedestrian backdrop',(0,3,1.6),(20,.2,3.2),wall)
for x in (-3,-1.8,1.8,3):box('Colonnade',(x,1.4,1.55),(.18,.25,3.1),wall,.018)
for y in range(-5,5):box('Walkway joint',(0,y,.001),(20,.009,.002),line)
for x in (-2,-1,0,1,2):box('Walkway joint',(x,0,.002),(.008,15,.002),line)
for o in bpy.data.objects:
 if o.type=='LIGHT':
  if 'rim' in o.name.lower():o.data.color=(1,.8,.65);o.data.energy=180
  elif 'fill' in o.name.lower():o.data.color=(.85,.92,1)
s.render.engine='BLENDER_EEVEE';s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100;s.render.fps=24;s.render.image_settings.file_format='PNG';s.world.color=(.25,.27,.3)
cam.data.type='ORTHO';cam.data.lens=50
# Camera-space type with emission ensures legibility during the full camera move.
white=mat('Caption dark',(.018,.025,.03));bs=white.node_tree.nodes.get('Principled BSDF');bs.inputs['Emission Color'].default_value=(.018,.025,.03,1);bs.inputs['Emission Strength'].default_value=.3
font=bpy.data.curves.new('Caption','FONT');font.body='ONE STICK. ONE WATCH.';txt=bpy.data.objects.new('Caption',font);bpy.context.collection.objects.link(txt);txt.parent=cam;font.materials.append(white)
small=bpy.data.curves.new('Prototype status','FONT');small.body='TSI / POSITIONING PROTOTYPE';label=bpy.data.objects.new('Prototype status',small);bpy.context.collection.objects.link(label);label.parent=cam;small.materials.append(white)
# Keep original action; bake evaluated transforms and corrected fingers into a self-contained animation.
action=rig.animation_data.action
original={}
for f in range(168):
 s.frame_set(1+f%48);bpy.context.view_layer.update();original[f]={b.name:(b.location.copy(),b.rotation_quaternion.copy(),b.scale.copy()) for b in rig.pose.bones}
rig.animation_data.action=None;rig.animation_data_create();rig.animation_data.action=bpy.data.actions.new('Phase 2 / carrying walk with grip refinements')
s.frame_start=1;s.frame_end=168

def smooth(t):return t*t*(3-2*t)
for f in range(168):
 s.frame_set(f+1);sec=f/24
 for b in rig.pose.bones:
  b.location,b.rotation_quaternion,b.scale=original[f][b.name]
  # Moderate curl adjustment rather than rigidly closing every joint.
  if b.name.endswith('_r') and any(n in b.name for n in ('index_','middle_','ring_','pinky_')):
   amount=.17 if '_01_' in b.name else .24
   b.rotation_quaternion=b.rotation_quaternion@Quaternion((1,0,0),amount)
  if b.name.startswith('thumb_') and b.name.endswith('_r'):b.rotation_quaternion=b.rotation_quaternion@Quaternion((0,1,0),-.12)
  b.keyframe_insert('location',frame=f+1);b.keyframe_insert('rotation_quaternion',frame=f+1);b.keyframe_insert('scale',frame=f+1)
 rig.location.y=-sec*.25;rig.keyframe_insert('location',frame=f+1);bpy.context.view_layer.update()
 hand=rig.matrix_world@rig.pose.bones['hand_r'].head
 palm=hand+Vector((-.018,-.105,-.005))
 module.location=palm-rotation@(grip_local*.1)
 hole=module.location+rotation@(aperture*.1)
 top=hole+Vector((0,0,.018));shaft.location=(top.x,top.y,top.z/2);shaft.dimensions.z=top.z
 wrist=rig.matrix_world@rig.pose.bones['hand_l'].head
 bone=rig.pose.bones['hand_l'];up=-(rig.matrix_world.to_3x3()@(bone.tail-bone.head)).normalized();n=Vector((0,-1,0));side=up.cross(n).normalized();n=side.cross(up).normalized()
 watch.rotation_euler=Matrix((side,up,n)).transposed().to_euler();watch.location=wrist+up*.035+n*.052
 body=Vector((-.05,rig.location.y-.08,.98));focus=module.location+rotation@Vector((0,.01,0))
 if sec<1.5:target=body;scale=3.65;offset=Vector((2.4,-5,1.1))
 elif sec<4.2:
  t=smooth((sec-1.5)/2.7);target=body.lerp(focus,t);scale=3.65+(.50-3.65)*t;offset=Vector((2.4,-5,1.1)).lerp(Vector((1,-5,1)),t)
 elif sec<5:target=focus;scale=.50;offset=Vector((1,-5,1))
 else:
  t=smooth((sec-5)/2);target=focus.lerp(watch.location,t);scale=.50+(.25-.50)*t;offset=Vector((1,-5,1)).lerp(Vector((1,-5,1.2)),t)
 cam.location=target+offset;cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale
 txt.location=(-scale*.44,-scale*.22,-3);font.size=scale*.022
 label.location=(-scale*.44,scale*.245,-3);small.size=scale*.010
 for o in (module,watch,shaft,cam,txt,label):
  for p in ('location','rotation_euler','scale'):o.keyframe_insert(p,frame=f+1)
 cam.data.keyframe_insert('ortho_scale',frame=f+1);font.keyframe_insert('size',frame=f+1);small.keyframe_insert('size',frame=f+1)
# Source assets in the base scene are already packed; pack everything to make the file portable.
bpy.ops.file.pack_all();s.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'tsi-phase2-v2.blend'))
(OUT/'mounting.json').write_text(json.dumps({'stepCylinderEntity':'#16928','sourceCylinderRadiusMm':12,'sourceCylinderAxis':list(axis),'glbApertureCenter':list(aperture),'shaftRadiusMm':11.8,'shaftInsertionMm':18,'shaftFit':'provisional, no measured shaft supplied','addedAppearance':'photo-derived red face, wrist band, orange tab; not STEP geometry','originalCadVertices':'unchanged','durationSeconds':7,'fps':24},indent=2))
(OUT/'frames').mkdir(exist_ok=True)
indices=(0,108,167) if os.getenv('TSI_PILOT')=='1' else range(168)
for f in indices:
 s.frame_set(f+1);s.render.filepath=str(OUT/'frames'/f'frame-{f:04d}.png');bpy.ops.render.render(write_still=True);print('FRAME',f,flush=True)
