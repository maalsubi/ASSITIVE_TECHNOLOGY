"""TSI film production setup. Preview is an unapproved positioning study.
Full rendering uses provisional fitting unless a measured configuration is supplied.
Usage: Blender --background --python this_file.py
Set TSI_FILM_MODE=final for the production sequence; TSI_MOUNT_CONFIG is optional.
"""
import bpy, math, os, json
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[2]
mode=os.getenv('TSI_FILM_MODE','preview')
config_path=os.getenv('TSI_MOUNT_CONFIG','')
config=json.loads(Path(config_path).read_text()) if config_path else {}
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'blender/tsi-cinematic-storyboard.blend'))
scene=bpy.context.scene
for obj in bpy.data.objects:
    if obj.type=='MESH': obj.hide_render=False
for o in list(bpy.data.objects):
    if any(s in o.name for s in ('watch enclosure','watch cover','woven strap','alert path')):
        bpy.data.objects.remove(o,do_unlink=True)
old=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=str(ROOT/'client/public/assets/tsi-watch-cad.glb'))
watch=bpy.data.objects.new('Single actual STEP watch / LEFT wrist',None)
bpy.context.collection.objects.link(watch)
for o in set(bpy.data.objects)-old-{watch}:
    if o.parent is None: o.parent=watch
bpy.context.view_layer.update()
verts=[o.matrix_world@Vector(c) for o in watch.children_recursive if o.type=='MESH' for c in o.bound_box]
size=max(max(v[i] for v in verts)-min(v[i] for v in verts) for i in range(3))
watch.scale=(.06/size,)*3
print('WATCH SIZE',size,'SCALE',tuple(watch.scale),flush=True)
rig=bpy.data.objects['Sam | anatomical body.rig']
module=bpy.data.objects['Actual TSI REV3 STEP-derived assembly']
shaft=bpy.data.objects['Illustrative walking shaft; junction unverified']
left_ob=bpy.data.objects['Left obstacle']; right_ob=bpy.data.objects['Right obstacle']
camera=scene.camera
scene.render.resolution_x=1920; scene.render.resolution_y=1080; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'; scene.render.fps=24
scene.render.engine='BLENDER_EEVEE'
scene.world.color=(.18,.19,.21)
# No sensor-origin graphics or communications mechanism are invented.
segments=[(7,'FROM DETECTION TO DIRECTION.'),(8,'ONE STICK. ONE WATCH.'),(9,'AN OBSTACLE IS DETECTED.'),(10,'RIGHT SIDE DETECTED.\nMODULE VIBRATES.'),(10,'LEFT SIDE DETECTED.\nWATCH VIBRATES.'),(7,'MOVE WITH CONFIDENCE.'),(7,'FROM DETECTION TO DIRECTION.')]
font=bpy.data.curves.new('Editorial captions','FONT'); font.align_x='LEFT'; font.size=.085
caption=bpy.data.objects.new('Film captions',font); bpy.context.collection.objects.link(caption); caption.parent=camera; caption.location=(-1.6,-.77,-3); caption.rotation_euler=(0,0,0)
mat=bpy.data.materials.new('Caption white'); mat.diffuse_color=(1,1,1,1); font.materials.append(mat)
label=bpy.data.curves.new('Production status','FONT'); label.size=.032
notice=bpy.data.objects.new('Unapproved preview label',label); bpy.context.collection.objects.link(notice); notice.parent=camera; notice.location=(-1.6,.8,-3); label.materials.append(mat)
label.body='POSITIONING PREVIEW / MOUNTING AND STRAP UNVERIFIED' if mode!='final' else 'TSI / PROVISIONAL CAD FIT / INTENDED BEHAVIOR'
out=ROOT/'blender/renders/tsi-demonstration'/mode; out.mkdir(parents=True,exist_ok=True)
frames=int(os.getenv('TSI_PREVIEW_FRAMES','48')) if mode=='preview' else 58*24
scene.frame_start=1; scene.frame_end=frames
for f in range(frames):
    seconds=f/24
    if mode=='preview': shot=1; phase=f/max(1,frames-1)
    else:
        elapsed=0
        for shot,(duration,text) in enumerate(segments):
            if seconds<elapsed+duration: break
            elapsed+=duration
        phase=(seconds-elapsed)/segments[shot][0]
    source=1+int((seconds*24)%40) if shot in (1,2,5) else 9
    scene.frame_set(source); bpy.context.view_layer.update()
    hand=rig.matrix_world@rig.pose.bones['hand_r'].head
    wrist=rig.matrix_world@rig.pose.bones['hand_l'].head
    offset=Vector(config.get('moduleOffsetMetres',[-.02,-.11,.02]))
    grip=hand+offset
    module.rotation_euler=config.get('moduleRotationRadians',[0,-math.pi/2,0])
    # Existing left-end aperture: provisional center from the leftmost CAD cross-section.
    module.location=(0,0,0)
    bpy.context.view_layer.update()
    points=[module.matrix_world.inverted() @ (o.matrix_world @ v.co) for o in module.children if o.type=='MESH' for v in o.data.vertices]
    min_x=min(v.x for v in points)
    rim=[v for v in points if v.x < min_x+.025]
    aperture=Vector((min_x,(min(v.y for v in rim)+max(v.y for v in rim))/2,(min(v.z for v in rim)+max(v.z for v in rim))/2))
    module.location=grip-(module.matrix_world.to_3x3()@aperture)
    shaft.location=(grip.x,grip.y,grip.z/2); shaft.dimensions.z=max(.3,grip.z-.02)
    watch.location=wrist+Vector(config.get('watchOffsetMetres',[0,-.065,.015])); watch.rotation_euler=config.get('watchRotationRadians',[math.pi/2,0,0])
    # Localized motion: only the module moves for right; only watch for left.
    if shot==3: module.location.x+=math.sin(f*1.7)*.0015
    if shot==4: watch.location.x+=math.sin(f*1.7)*.0015
    left_ob.hide_render=shot!=4; right_ob.hide_render=shot not in (2,3)
    target=grip if shot==3 else wrist if shot==4 else Vector((0,0,.9))
    scale=1 if shot in (3,4) else 3.5-.15*phase
    camera.location=target+Vector((2.4,-4,1.3))
    camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler(); camera.data.ortho_scale=scale
    font.body=segments[shot][1]
    scene.render.filepath=str(out/f'frame-{f:04}.png')
    if f==0:
        bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'blender/tsi-demonstration-production.blend'))
    bpy.ops.render.render(write_still=True)
    print('FRAME',f,flush=True)
