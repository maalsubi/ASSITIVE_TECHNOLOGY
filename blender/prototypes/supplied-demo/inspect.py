import bpy,json
from pathlib import Path
O=Path(__file__).resolve().parent
s=bpy.context.scene;s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.fps=24;s.render.image_settings.file_format='JPEG';s.view_settings.view_transform='Standard'
ed=s.sequence_editor_create();v=ed.strips.new_movie('Supplied demonstration','/Users/maal/Downloads/gemini_generated_video_8c5061d2.mp4',channel=1,frame_start=1)
print('VIDEO',v.frame_duration,v.fps,flush=True)
(O/'metadata.json').write_text(json.dumps({'frames':v.frame_duration,'fps':v.fps,'duration':v.frame_duration/v.fps,'size':[v.elements[0].orig_width,v.elements[0].orig_height]},indent=2))
for i in range(12):
 f=1+int((v.frame_duration-1)*i/11);s.frame_set(f);s.render.filepath=str(O/f'sample-{i:02d}.jpg');bpy.ops.render.render(write_still=True)
