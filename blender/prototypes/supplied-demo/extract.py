import bpy
from pathlib import Path
O=Path(__file__).resolve().parent;(O/'source-frames').mkdir(exist_ok=True)
s=bpy.context.scene;s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.fps=24;s.render.image_settings.file_format='PNG';s.view_settings.view_transform='Standard'
e=s.sequence_editor_create();v=e.strips.new_movie('Supplied video','/Users/maal/Downloads/gemini_generated_video_8c5061d2.mp4',channel=1,frame_start=1)
s.frame_start=1;s.frame_end=240;s.render.filepath=str(O/'source-frames/frame-');bpy.ops.render.render(animation=True)
