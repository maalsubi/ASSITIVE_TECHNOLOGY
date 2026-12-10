"""Editorial enhancement of supplied footage, retaining the source unchanged."""
from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
import math
O=Path(__file__).resolve().parent;R=O.parents[2];F=O/'edited-frames';F.mkdir(exist_ok=True)
regular='/System/Library/Fonts/Supplemental/Arial.ttf';bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def font(n,b=False):return ImageFont.truetype(bold if b else regular,n)
photos={}
def source(n):
 if n not in photos:photos[n]=Image.open(O/'source-frames'/f'frame-{n:04d}.png').convert('RGB')
 return photos[n].copy()
real=Image.open('/Users/maal/Downloads/WhatsApp Image 2026-11-08 at 14.03.38 (2).jpeg').convert('RGB')
logo=Image.open(R/'client/public/assets/tsi-logo-2026.jpg').convert('RGB')
for f in range(480):
 t=f/24
 if t<4:stage=0;im=source(1+min(28,int(t*14)))
 elif t<6:stage=1;im=source(4+min(24,int((t-4)*15)))
 elif t<10:stage=1;im=source(101+min(12,int((t-6)*10)))
 elif t<12:stage=2;im=source(141+min(15,int((t-10)*10)))
 elif t<16:stage=2;im=source(164+min(16,int((t-12)*10)))
 else:
  stage=3;im=Image.new('RGB',(1280,720),(244,243,240));photo=ImageOps.contain(real,(900,552));im.paste(photo,(380+(900-photo.width)//2,(576-photo.height)//2))
 if t<6 or 10<=t<12:
  fitted=ImageOps.contain(im,(905,576));canvas=Image.new('RGB',(1280,720),(25,29,33));canvas.paste(fitted,(375+(905-fitted.width)//2,(576-fitted.height)//2));im=canvas
 d=ImageDraw.Draw(im);d.rectangle((0,0,375,720),fill=(25,29,33));d.rectangle((375,576,1280,720),fill=(25,29,33));d.rectangle((375,576,1280,581),fill=(181,30,40))
 d.text((36,35),'TSI / HOW IT WORKS',font=font(15,True),fill=(204,208,211))
 if stage==0:
  title='ONE STICK.\nONE WATCH.';main='RIGHT HAND';sub='Walking-stick module';inactive='LEFT WRIST';inactive2='One vibration watch';bottom='A distinct cue for each side.';detail='Normal walking: both devices remain inactive.'
 elif stage==1:
  title='RIGHT-SIDE\nOBSTACLE';main='STICK MODULE';sub='VIBRATES';inactive='LEFT WRIST WATCH';inactive2='INACTIVE';bottom='RIGHT SIDE  →  STICK MODULE';detail='The left-wrist watch stays inactive.'
 elif stage==2:
  title='LEFT-SIDE\nOBSTACLE';main='LEFT WRIST WATCH';sub='VIBRATES';inactive='STICK MODULE';inactive2='INACTIVE';bottom='LEFT SIDE  →  WRIST WATCH';detail='The walking-stick module stays inactive.'
 else:
  title='MOVE WITH\nCONFIDENCE.';main='ONE CLEAR CUE.';sub='One direction at a time.';inactive='TECHO SPARK';inactive2='INDUSTRIES';bottom='ONE SYSTEM. DIRECTIONAL FEEDBACK.';detail='Right: stick module. Left: wrist watch.'
 d.multiline_text((36,115),title,font=font(36,True),fill='white',spacing=8)
 d.rectangle((36,253,87,258),fill=(229,51,59));d.text((36,297),main,font=font(20,True),fill=(255,255,255));d.text((36,331),sub,font=font(23,True),fill=(255,113,120) if stage in (1,2) else (218,222,225))
 d.text((36,416),inactive,font=font(17,True),fill=(181,188,193));d.text((36,445),inactive2,font=font(19),fill=(218,222,225));d.text((36,666),'ILLUSTRATIVE DEMONSTRATION',font=font(12),fill=(177,184,190))
 d.text((410,609),bottom,font=font(26,True),fill='white');d.text((410,653),detail,font=font(19),fill=(215,220,223))
 if stage==3:
  mark=ImageOps.contain(logo,(290,153));im.paste(mark,(36,495))
 # Cover the source's inconsistent/garbled titles with clear editorial captions.
 im.save(F/f'frame-{f:04d}.jpg',quality=94,subsampling=0)
media=R/'client/public/media';media.mkdir(exist_ok=True)
Image.open(F/'frame-0000.jpg').save(media/'tsi-working-demo.webp',quality=88)
print('Composed 480 frames / 20 seconds; inconsistent watch-on-stick-arm wide shot excluded.')
