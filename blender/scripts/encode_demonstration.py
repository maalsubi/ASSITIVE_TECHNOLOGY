"""Encode rendered preview/final frames with FFmpeg (imageio-ffmpeg supported)."""
import os, subprocess, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
mode=os.getenv('TSI_FILM_MODE','preview')
frames=ROOT/'blender/renders/tsi-demonstration'/mode
encoder=shutil.which('ffmpeg')
if not encoder:
    import imageio_ffmpeg
    encoder=imageio_ffmpeg.get_ffmpeg_exe()
name='tsi-demonstration-preview' if mode=='preview' else 'tsi-demonstration'
out=ROOT/'client/public/assets'/f'{name}.mp4'
subprocess.run([encoder,'-y','-framerate','24','-i',str(frames/'frame-%04d.png'),'-frames:v','48' if mode=='preview' else '1392','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],check=True)
subprocess.run([encoder,'-y','-i',str(frames/'frame-0000.png'),'-frames:v','1',str(ROOT/'client/public/assets/tsi-demonstration-poster.jpg')],check=True)
print(out)
