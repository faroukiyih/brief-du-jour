import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda n,s:ImageFont.truetype(f'/home/user/brief-du-jour/fonts/{n}.ttf',s)
OR=(255,196,60);NOIR=(10,14,13);VERT=(9,46,34)
p=(1+5**.5)/2;V=np.array([(0,a,b*p) for a in(1,-1) for b in(1,-1)]+[(a,b*p,0) for a in(1,-1) for b in(1,-1)]+[(a*p,0,b) for a in(1,-1) for b in(1,-1)],float);V/=np.linalg.norm(V[0])
def rot(a,b,c):
    A=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);B=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]]);C=np.array([[np.cos(c),-np.sin(c),0],[np.sin(c),np.cos(c),0],[0,0,1]]);return A@B@C
E=[(i,j) for i in range(12) for j in range(i) if V[i]@V[j]>.4]
Fc=np.array([V[i]+V[j]+V[k] for i in range(12) for j in range(i) for k in range(j) if V[i]@V[j]>.4 and V[j]@V[k]>.4 and V[i]@V[k]>.4]);Fc/=np.linalg.norm(Fc[0])
def ballon(S):
    R=rot(.42,.3,.2);v=V@R.T;f=Fc@R.T;y,x=np.mgrid[:S,:S];x=(x+.5)/S*2-1;y=1-(y+.5)/S*2;r2=x*x+y*y;z=np.sqrt(np.clip(1-r2,0,1));P=np.stack([x,y,z],-1)
    dp=P@v.T;df=P@f.T;a=dp.max(-1);pent=a>.9393 
    d5=a-.9393;b=np.sort(df,-1);cout=(b[...,-1]-b[...,-2]<.016)&~pent;bord=np.abs(d5)<.006
    # pentagones a bords droits : plus proche sommet, limite = plan tronque
    c=np.where(pent[...,None],np.array([22,26,26.]),np.array([240,238,228.]));c=np.where((cout|bord)[...,None],np.array([95,98,96.]),c)
    l=np.array([-.45,.6,.66]);l/=np.linalg.norm(l);s=np.clip(P@l,0,1);k=.22+.9*s;h=np.clip(P@((l+[0,0,1])/np.linalg.norm(l+[0,0,1])),0,1)**60
    c=c*k[...,None]+h[...,None]*70;al=np.clip((1-np.sqrt(r2))*S/2,0,1);return Image.fromarray(np.dstack([np.clip(c,0,255),al*255]).astype(np.uint8))
def fond(w,h,cx=.5,cy=.45):
    y,x=np.mgrid[:h,:w];d=np.hypot((x/w-cx)*w/max(w,h)*1.0,(y/h-cy)*h/max(w,h));k=np.exp(-(d/.36)**2)[...,None];return Image.fromarray((np.array(NOIR)*(1-k)+np.array((16,84,60))*k).astype(np.uint8))
def fissure(im,cx,cy,r):
    pts=[(.10,-1.0),(-.06,-.62),(.13,-.44),(-.10,-.10),(.12,.08),(-.05,.40),(.09,.56),(-.04,1.0)];br=[((-.10,-.10),(-.36,.02),(-.44,.2)),((.13,-.44),(.38,-.36),(.52,-.18)),((.12,.08),(.34,.2),(.4,.42)),((-.05,.40),(-.27,.5),(-.34,.66))]
    q=lambda t:[(cx+a*r,cy+b*r) for a,b in t];g=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(g)
    def trait(w,c):
        P=q(pts);n=len(P)
        for i in range(n-1):d.line((*P[i],*P[i+1]),fill=c,width=int(w*(1-.55*abs(i-3)/3)));d.ellipse((P[i][0]-w*.2,P[i][1]-w*.2,P[i][0]+w*.2,P[i][1]+w*.2),fill=c)
        for b in br:d.line(q(b),fill=c,width=max(2,int(w*.42)),joint='curve')
    trait(r*.125,(8,8,8,255));trait(r*.075,OR+(255,));gl=g.filter(ImageFilter.GaussianBlur(r*.06));im.alpha_composite(Image.blend(Image.new('RGBA',im.size,(0,0,0,0)),gl,.8));im.alpha_composite(g)
S=1600;L=fond(S,S).convert('RGBA');b=ballon(1060);L.alpha_composite(b,(270,150));fissure(L,800,680,520)
d=ImageDraw.Draw(L);d.text((800,1385),'DESTINS',font=F('titre',250),fill=(255,255,255),anchor='mm',stroke_width=16,stroke_fill=NOIR)
L.convert('RGB').resize((800,800),Image.LANCZOS).save('logo-destins-de-cracks.png')
B=fond(2560,1440,.5,.5).convert('RGBA');d=ImageDraw.Draw(B)
b=ballon(360);B.alpha_composite(b,(545,540));fissure(B,725,720,177)
d.text((950,670),'DESTINS',font=F('titre',205),fill=(255,255,255),anchor='lm');w=d.textlength('DESTINS ',font=F('titre',205));d.text((950+w,670),'DE CRACKS',font=F('titre',205),fill=OR,anchor='lm')
d.text((956,810),'Les histoires les plus folles du foot',font=F('semi',58),fill=(220,230,225),anchor='lm')
B.convert('RGB').save('banniere-destins-de-cracks.png')
a=Image.new('RGB',(1500,700),(60,60,60));a.paste(Image.open('logo-destins-de-cracks.png').resize((600,600)),(20,50));a.paste(B.convert('RGB').resize((850,478)),(635,110));a.save('vue.png')
