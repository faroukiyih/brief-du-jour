# banniere.py SCENE.png SORTIE.jpg : bannière YouTube 2560x1440 (zone visible partout : 1546x423 au centre)
from PIL import Image,ImageFilter,ImageDraw,ImageFont
import numpy as np,sys
a=Image.open(sys.argv[1]).convert('RGB');W,H=2560,1440;g=np.linspace(0,1,H)[:,None,None];b=np.zeros((H,W,3),np.float32)+np.array([14,24,38])*(1-g)**1.3+np.array([3,5,7])
w,h=1560,878;s=np.asarray(a.resize((w,h),Image.LANCZOS),np.float32);x0,y0=920,290
yy,xx=np.mgrid[0:h,0:w];f=np.clip(np.minimum(np.minimum(xx/330,(w-xx)/260),np.minimum(yy/210,(h-yy)/150)),0,1);f=f*f*(3-2*f);b[y0:y0+h,x0:x0+w]=b[y0:y0+h,x0:x0+w]*(1-f[...,None])+s*f[...,None]
rs=np.random.RandomState(1);r=Image.new('L',(W,H));d=ImageDraw.Draw(r)
for _ in range(1500):
    x,y=rs.randint(-20,W+20),rs.randint(-60,H);l=rs.randint(25,70);d.line((x,y,x-l*.06,y+l),fill=int(rs.randint(18,70)),width=1+int(rs.rand()>.8))
b+=np.asarray(r.filter(ImageFilter.GaussianBlur(.7)),np.float32)[...,None]*np.array([.6,.78,1])*.8
im=Image.fromarray(np.clip(b,0,255).astype(np.uint8));d=ImageDraw.Draw(im);F=sys.path[0]+'/../fonts/'
d.text((545,540),"It's Time\nTo Sleep",font=ImageFont.truetype(F+'bold.ttf',124),fill=(255,255,255),spacing=4);d.text((550,832),"Pluie, orage et musique douce",font=ImageFont.truetype(F+'med.ttf',40),fill=(200,212,228));im.save(sys.argv[2],quality=92)
