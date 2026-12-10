"""Read-only source preservation verification."""
from pathlib import Path
import subprocess,hashlib,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
names=subprocess.check_output(['git','ls-files','-z'],cwd=R).split(b'\0');changed=[]
for n in names:
 if not n:continue
 p=n.decode()
 if p=='client/src/components/Brand.tsx':continue
 old=subprocess.check_output(['git','show','HEAD:'+p],cwd=R)
 f=R/p
 if not f.exists() or hashlib.sha256(f.read_bytes()).digest()!=hashlib.sha256(old).digest():changed.append(p)
assert not changed,changed
steps=[R/'blender/cad/TSI-REV3.step',R/'blender/cad/TSI-Wrist-Band.step',Path('/Users/maal/Downloads/TSI REV3.step'),Path('/Users/maal/Downloads/TSI Wrist Band.step')]
result={'unrelatedTrackedFilesChanged':changed,'originalStepSha256':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in steps if p.exists()},'logoSourceMatchesCopy':hashlib.sha256((R/'client/public/assets/tsi-logo-2026.jpg').read_bytes()).digest()==hashlib.sha256(Path('/Users/maal/Downloads/WhatsApp Image 2026-11-08 at 14.17.35.jpeg').read_bytes()).digest()}
(O/'preservation-check.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
