"""Encode with installed Blender's built-in FFmpeg; no external downloads."""
import bpy,json,struct
from pathlib import Path
O=Path(__file__).resolve().parent
frames=sorted((O/'frames').glob('frame-*.png'));assert len(frames)==168,len(frames)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.view_settings.view_transform='Standard';s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100;s.render.fps=24;s.frame_start=1;s.frame_end=168
ed=s.sequence_editor_create();st=ed.strips.new_image('Rendered positioning prototype',str(frames[0]),channel=1,frame_start=1)
for f in frames[1:]:st.elements.append(f.name)
s.render.image_settings.media_type='VIDEO';s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='HIGH';s.render.ffmpeg.ffmpeg_preset='GOOD';s.render.ffmpeg.audio_codec='NONE';s.render.filepath=str(O/'tsi-phase2-v2.mp4')
bpy.ops.render.render(animation=True)
assert (O/'tsi-phase2-v2.mp4').stat().st_size>100000
ed.strips.remove(st);video=ed.strips.new_movie('Decode check',str(O/'tsi-phase2-v2.mp4'),channel=1,frame_start=1)
assert video.frame_duration==168,(video.frame_duration,video.fps)
s.render.image_settings.media_type='IMAGE';s.render.image_settings.file_format='JPEG';s.render.resolution_percentage=50
for f in (1,109,168):
 s.frame_set(f);s.render.filepath=str(O/f'decoded-{f:03d}.jpg');bpy.ops.render.render(write_still=True)
(O/'video-validation.json').write_text(json.dumps({'frameCount':video.frame_duration,'fps':video.fps,'durationSeconds':video.frame_duration/video.fps,'resolution':[1920,1080],'codec':'H264','audio':'silent','decodeSamples':[1,109,168]},indent=2))
print('VALIDATED 168 frames, 7 seconds, 1080p H264; first/module/watch frames decoded.',flush=True)
