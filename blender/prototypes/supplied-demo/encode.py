import bpy,json
from pathlib import Path
O=Path(__file__).resolve().parent;R=O.parents[2];M=R/'client/public/media'
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.view_settings.view_transform='Standard';s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.fps=24;s.frame_start=1;s.frame_end=480
ed=s.sequence_editor_create();st=ed.strips.new_image('Enhanced supplied film',str(O/'edited-frames/frame-0000.jpg'),channel=1,frame_start=1)
for f in range(1,480):st.elements.append(f'frame-{f:04d}.jpg')
for i,(name,start) in enumerate((('intro',1),('right',97),('left',241),('closing',385))):
 a=ed.strips.new_sound(name,str(O/f'{name}.aiff'),channel=i+2,frame_start=start);print('NARRATION',name,'frames',a.frame_duration,flush=True)
 assert a.frame_final_end<= (97,241,385,481)[i],f'{name} narration exceeds scene'
s.render.image_settings.media_type='VIDEO';s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='HIGH';s.render.ffmpeg.ffmpeg_preset='GOOD';s.render.ffmpeg.audio_codec='AAC';s.render.ffmpeg.audio_bitrate=128;s.render.filepath=str(M/'tsi-working-demo.mp4')
bpy.ops.wm.save_as_mainfile(filepath=str(O/'tsi-working-edit.blend'));bpy.ops.render.render(animation=True)
for x in list(ed.strips):ed.strips.remove(x)
v=ed.strips.new_movie('Export validation',str(M/'tsi-working-demo.mp4'),channel=1,frame_start=1);assert v.frame_duration==480,(v.frame_duration,v.fps)
s.render.image_settings.media_type='IMAGE';s.render.image_settings.file_format='JPEG'
for f in (1,170,330,470):
 s.frame_set(f);s.render.filepath=str(O/f'export-check-{f:03d}.jpg');bpy.ops.render.render(write_still=True)
(O/'validation.json').write_text(json.dumps({'frames':v.frame_duration,'fps':v.fps,'duration':20,'resolution':[1280,720],'codec':'H264','audio':'AAC, installed system voice Samantha','sampleFramesDecoded':[1,170,330,470]},indent=2))
print('VALIDATED enhanced 20-second demonstration',flush=True)
