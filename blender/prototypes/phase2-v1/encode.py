"""Encode the 144-frame prototype with the already installed FFmpeg binary."""
from pathlib import Path
import subprocess, json, hashlib
ROOT=Path(__file__).resolve().parent
FF=Path('/private/tmp/tsi-film-ffmpeg/imageio_ffmpeg/binaries/ffmpeg-macos-aarch64-v9.0')
assert FF.exists(), 'Existing FFmpeg is unavailable; do not download without permission.'
frames=list((ROOT/'frames').glob('frame-*.png'))
assert len(frames)==144, f'Expected 144 rendered frames, found {len(frames)}'
subprocess.run([str(FF),'-y','-framerate','24','-i',str(ROOT/'frames/frame-%04d.png'),'-frames:v','144','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(ROOT/'tsi-phase2-prototype.mp4')],check=True)
subprocess.run([str(FF),'-y','-i',str(ROOT/'frames/frame-0096.png'),'-frames:v','1','-update','1',str(ROOT/'poster.jpg')],check=True)
subprocess.run([str(FF),'-v','error','-i',str(ROOT/'tsi-phase2-prototype.mp4'),'-f','null','-'],check=True)
manifest=json.loads((ROOT/'preserved-files.json').read_text()); project=ROOT.parents[2]
changed=[p for p,digest in manifest.items() if hashlib.sha256((project/p).read_bytes()).hexdigest()!=digest]
assert not changed, f'Existing file changes: {changed}'
print('VALIDATED: 144 frames encoded and decoded. All preserved website, server, and original STEP file hashes unchanged.')
