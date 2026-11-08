"""Standalone six-second prototype. Never writes website or original CAD files."""
import bpy, math, os, json
import numpy as np
from pathlib import Path
from mathutils import Vector, Matrix
ROOT=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'blender/tsi-cinematic-storyboard.blend'))
scene=bpy.context.scene
for o in list(bpy.data.objects):
    if o.type not in ('ARMATURE','MESH','LIGHT','CAMERA') or any(s in o.name for s in ('watch enclosure','watch cover','woven strap','alert path','obstacle','STEP solid','Actual TSI','Illustrative walking')):
        if o.type not in ('LIGHT','CAMERA','ARMATURE'): bpy.data.objects.remove(o,do_unlink=True)
for o in bpy.data.objects:
    if o.type=='MESH':o.hide_render=False
rig=bpy.data.objects['Sam | anatomical body.rig']; camera=scene.camera

def cad(file,name):
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=str(ROOT/'client/public/assets'/file))
    meshes=[o for o in set(bpy.data.objects)-before if o.type=='MESH']
    group=bpy.data.objects.new(name,None); bpy.context.collection.objects.link(group)
    for o in meshes:
        o.parent=group
        for m in o.data.materials:
            bs=m.node_tree.nodes.get('Principled BSDF') if m.use_nodes else None
            if bs:bs.inputs['Alpha'].default_value=1
    bpy.context.view_layer.update()
    return group,meshes
module,module_meshes=cad('tsi-rev3-cad.glb','Actual module / RIGHT hand')
watch,watch_meshes=cad('tsi-watch-cad.glb','Single actual watch / LEFT wrist')
# GLBs use 0.01 Blender units per CAD mm; 0.1 restores metres.
module.scale=(.1,)*3; watch.scale=(.1,)*3
# Infer circular aperture center from the leftmost planar rim; retain source meshes.
points=np.array([tuple(o.matrix_world@v.co) for o in module_meshes for v in o.data.vertices])
minx=points[:,0].min(); rim=points[points[:,0]<minx+.006]
yz=rim[:,1:]; A=np.column_stack((2*yz[:,0],2*yz[:,1],np.ones(len(yz))))
fit=np.linalg.lstsq(A,(yz**2).sum(axis=1),rcond=None)[0]
center=Vector((float(minx),float(fit[0]),float(fit[1])))
radii=np.sqrt(((yz-fit[:2])**2).sum(axis=1)); radius=float(np.quantile(radii,.25))*.1*.9
radius=min(.022,max(.008,radius))
bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=radius,depth=1)
shaft=bpy.context.object; shaft.name='Provisional shaft / existing aperture axis'
mat=bpy.data.materials.new('Brushed shaft'); mat.diffuse_color=(.25,.28,.31,1); mat.use_nodes=True
bs=mat.node_tree.nodes.get('Principled BSDF'); bs.inputs['Metallic'].default_value=.75; bs.inputs['Roughness'].default_value=.3; shaft.data.materials.append(mat)
# Simple architectural setting built locally; no external assets.
def cube(name,loc,dim,color):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object;o.name=name;o.dimensions=dim
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);o.data.materials.append(m);return o
cube('Corridor wall',(0,3,1.4),(12,.15,2.8),(.48,.49,.5))
for x in (-2.8,2.8):cube('Architectural column',(x,1,1.5),(.3,.4,3),(.3,.32,.34))
for y in (-3,-1.5,0,1.5):cube('Floor expansion joint',(0,y,.002),(12,.008,.003),(.05,.06,.07))
scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=1920;scene.render.resolution_y=1080;scene.render.resolution_percentage=100;scene.render.fps=24
scene.render.image_settings.file_format='PNG';scene.world.color=(.12,.13,.15)
camera.data.type='ORTHO'
font=bpy.data.curves.new('Prototype label','FONT');font.size=.028;font.body='PHASE 2 / PROVISIONAL MOUNTING AND WRIST ATTACHMENT'
text=bpy.data.objects.new('Prototype label',font);bpy.context.collection.objects.link(text);text.parent=camera;text.location=(-1.55,.79,-3)
m=bpy.data.materials.new('White caption');m.diffuse_color=(1,1,1,1);font.materials.append(m)
frames=144
pilot=os.getenv('TSI_PILOT')=='1'
indices=[0,72,132] if pilot else range(frames)
(OUT/'frames').mkdir(exist_ok=True)
metadata={'durationSeconds':6,'fps':24,'resolution':[1920,1080],'moduleScale':.1,'watchScale':.1,'inferredApertureCenter':list(center),'provisionalShaftRadiusMetres':radius,'insertionDepth':'unverified','strap':'not present; not invented','grip':'existing carrying pose; ergonomic contact requires review'}
(OUT/'geometry-notes.json').write_text(json.dumps(metadata,indent=2))
def smooth(a):return a*a*(3-2*a)
def update(f):
    sec=f/24;scene.frame_set(1+(f%48));bpy.context.view_layer.update()
    # Translate the existing walk through the corridor without altering its anatomy.
    rig.location.y=-sec*.12;bpy.context.view_layer.update()
    hand=rig.matrix_world@rig.pose.bones['hand_r'].head
    palm=hand+Vector((-.015,-.105,.015))
    module.rotation_euler=(0,-math.pi/2,0);module.location=(0,0,0);bpy.context.view_layer.update()
    module.location=palm-module.matrix_world.to_3x3()@center
    shaft.location=(palm.x,palm.y,palm.z/2);shaft.dimensions.z=palm.z
    bone=rig.pose.bones['hand_l'];wrist=rig.matrix_world@bone.head
    up=-(rig.matrix_world.to_3x3()@(bone.tail-bone.head)).normalized();normal=Vector((0,-1,0));side=up.cross(normal).normalized();normal=side.cross(up).normalized()
    watch.rotation_euler=Matrix((side,up,normal)).transposed().to_euler();watch.location=wrist+up*.025+normal*.043
    body=Vector((0,rig.location.y,.95))
    if sec<2:target=body;scale=3.8
    elif sec<4:
        t=smooth((sec-2)/2);target=body.lerp(palm+Vector((0,0,.07)),t);scale=3.8+(0.7-3.8)*t
    else:
        t=smooth((sec-4)/2);target=(palm+Vector((0,0,.07))).lerp(watch.location,t);scale=.7+(.48-.7)*t
    camera.location=target+Vector((2.2,-4.8,1.3));camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler();camera.data.ortho_scale=scale
    text.location=(-scale*.46,scale*.24,-3);font.size=scale*.009
    scene.render.filepath=str(OUT/'frames'/f'frame-{f:04}.png')
for f in indices:
    update(f)
    if f==0:bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'prototype-scene.blend'))
    bpy.ops.render.render(write_still=True);print('FRAME',f,flush=True)
