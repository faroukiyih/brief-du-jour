import numpy as np
from PIL import Image,ImageFilter
o=Image.new('RGB',(1550,640),(40,40,40))
from PIL import ImageDraw
for i,k in enumerate(['duo','roi','kint']):
    r=Image.open(f'r-{k}.png').convert('RGBA').resize((800,800),Image.LANCZOS);S=800;y,x=np.mgrid[:S,:S]
    g=np.exp(-((np.hypot(x-400,y-400))/330)**2)[...,None];c={'duo':(16,92,64),'roi':(20,104,72),'kint':(120,72,14)}[k]
    b=Image.fromarray((np.array([5,10,10])*(1-g)+np.array(c)*g).astype(np.uint8)).convert('RGBA')
    a=np.asarray(r).astype(float);h=a[...,:3]*(a[...,:3].max(-1,keepdims=True)>225)*(a[...,3:]/255);h=np.asarray(Image.fromarray(h.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16))).astype(float)
    b=np.asarray(Image.alpha_composite(b,r).convert('RGB')).astype(float);b=255-(255-b)*(255-h*.55)/255;im=Image.fromarray(b.clip(0,255).astype(np.uint8));im.save(f'logo-{k}.png')
    o.paste(im.resize((500,500),Image.LANCZOS),(i*520,0));m=im.resize((110,110),Image.LANCZOS);mk=Image.new('L',(440,440));ImageDraw.Draw(mk).ellipse((0,0,439,439),fill=255);o.paste(m,(i*520+195,515),mk.resize((110,110),Image.LANCZOS))
o.save('vue3.png')
