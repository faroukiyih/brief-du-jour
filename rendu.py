"""Le Brief du Jour - Short 1080x1920. python3 rendu.py AAAA-MM-JJ [t ...] (temps = apercus)
Lit AAAA-MM-JJ/config.json, voix.mp3, sous-titres.srt, images/*.jpg + *.credit"""
import json,re,subprocess,sys
from pathlib import Path
from multiprocessing import get_context
from PIL import Image,ImageDraw,ImageFont,ImageFilter
KIT=Path(__file__).parent;ICI=KIT/sys.argv[1];CFG=json.loads((ICI/'config.json').read_text());W,H,FPS=1080,1920,30
NAVY=(12,18,38);RED=(230,40,50);WHITE=(255,255,255);GREY=(190,200,220)
TI,SB,BO,ME=[str(KIT/'fonts'/f'{n}.ttf') for n in('titre','semi','bold','med')]
F=lambda p,s:ImageFont.truetype(p,s)
DATE=CFG['date'];SORTIE=ICI/f'brief-{sys.argv[1]}.mp4'
def srt(p):
    o=[]
    for b in p.read_text().strip().split('\n\n'):
        l=b.splitlines();t=re.findall(r'(\d+):(\d+):(\d+),(\d+)',l[1])
        s=[int(h)*3600+int(m)*60+int(x)+int(ms)/1000 for h,m,x,ms in t];o.append((s[0],s[1],' '.join(l[2:])))
    return o
SUB=srt(ICI/'sous-titres.srt');VOIX=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(ICI/'voix.mp3')]));DUREE=VOIX+.6
# scene : debut, fin, image, numero, titre[], badges (separes par ' · '), mention ; image null = carte de fin
SEG=[tuple(x) for x in CFG['scenes']]
def couvre(i,w,h,fx=.5,fy=.4):
    r=max(w/i.width,h/i.height);i=i.resize((int(i.width*r)+1,int(i.height*r)+1),Image.LANCZOS)
    x=int((i.width-w)*fx);y=int((i.height-h)*fy);return i.crop((x,y,x+w,y+h))
BW,BH=int(W*1.12),int(H*1.12);IM={};CRED={}
FX=CFG.get('cadrage',{});PORT=set(CFG.get('portraits',[]))
for s in SEG:
    n=s[2]
    if not n or n in IM: continue
    im=Image.open(ICI/'images'/f'{n}.jpg').convert('RGB');b=couvre(im,BW,BH,FX.get(n,.5))
    if n in PORT:
        b=b.filter(ImageFilter.GaussianBlur(50)).point(lambda v:int(v*.5))
        v=im.resize((760,int(im.height*760/im.width)),Image.LANCZOS);b.paste(v,((BW-760)//2,330))
    IM[n]=b;CRED[n]=(ICI/'images'/f'{n}.credit').read_text().strip()
def logo(s):
    k=4;i=Image.new('RGBA',(s*k,s*k),(0,0,0,0));d=ImageDraw.Draw(i);S=s*k
    d.ellipse((0,0,S-1,S-1),fill=NAVY);d.ellipse((S*.06,S*.06,S*.94,S*.94),outline=RED,width=int(S*.025))
    d.text((S/2,S*.42),'BRIEF',font=F(TI,int(S*.34)),fill=WHITE,anchor='mm')
    d.rounded_rectangle((S*.25,S*.6,S*.75,S*.75),int(S*.02),fill=RED);d.text((S/2,S*.675),'DU JOUR',font=F(BO,int(S*.105)),fill=WHITE,anchor='mm')
    return i.resize((s,s),Image.LANCZOS)
L1,L2=logo(150),logo(320)
OMB=Image.new('L',(1,H),0)
for y in range(H):
    a=200*(1-y/420) if y<420 else 0;j=H-y
    if j<1150:a=max(a,235*(1-j/1150)**.8)
    OMB.putpixel((0,y),int(a))
OMB=OMB.resize((W,H));FOND=Image.new('RGB',(W,H),(8,12,28))
def coupe(t,f,d,m):
    L,c=[],''
    for x in t.split(' '):
        z=(c+' '+x).strip()
        if d.textlength(z,font=f)>m and c:L.append(c);c=x
        else:c=z
    return L+[c]
def ajuste(d,t,p,s,m):
    while d.textlength(t,font=F(p,s))>m:s-=2
    return F(p,s)
def image(t):
    a,b,nom,num,titre,sous,mention=next(s for s in SEG if s[0]<=t<s[1]);k=t-a
    if nom:
        z=1+.06*min(1,k/(b-a));cw,ch=BW/z,BH/z;x,y=(BW-cw)/2,(BH-ch)/2
        fr=IM[nom].resize((W,H),Image.BILINEAR,box=(x,y,x+cw,y+ch));fr=Image.composite(FOND,fr,OMB)
    else:fr=Image.new('RGB',(W,H),NAVY)
    d=ImageDraw.Draw(fr,'RGBA');d.rectangle((0,120,W,236 if CFG.get('une') else 212),fill=NAVY+(235,))
    if not CFG.get('une'):d.rectangle((0,212,W,220),fill=RED)
    fr.paste(L1,(60,98),L1);d.text((228,168),'LE BRIEF DU JOUR',font=F(TI,66),fill=WHITE,anchor='lm');d.text((W-50,168),DATE,font=F(SB,32),fill=GREY,anchor='rm')
    if CFG.get('une'): # titre principal, visible sur toutes les images
        u='À LA UNE : '+CFG['une'];d.rectangle((0,236,W,338),fill=RED);d.text((W/2,290),u,font=ajuste(d,u,TI,84,1000),fill=WHITE,anchor='mm');fr.paste(L1,(60,98),L1)
    if not nom:
        d.text((W/2,730),'ABONNE-TOI',font=F(TI,220),fill=WHITE,anchor='mm');d.text((W/2,900),'pour ton prochain brief',font=F(SB,68),fill=GREY,anchor='mm');fr.paste(L2,((W-320)//2,1020),L2);return fr
    dec=225 if nom in PORT else 0;y=870+dec
    if num:
        r=78*(.6+.4*min(1,k/.18));cy=690+dec;d.ellipse((W/2-r,cy-r,W/2+r,cy+r),fill=RED);d.text((W/2,cy+4),num,font=F(TI,int(r*1.5)),fill=WHITE,anchor='mm')
    for l in titre:d.text((W/2,y),l,font=ajuste(d,l,TI,168,980),fill=WHITE,anchor='mm',stroke_width=2,stroke_fill=(8,12,28));y+=150
    y-=20
    for l in (sous.split(' · ') if sous else []):
        f=ajuste(d,l,BO,50,900);w=d.textlength(l,font=f)/2+26;d.rounded_rectangle((W/2-w,y-36,W/2+w,y+36),14,fill=RED+(235,));d.text((W/2,y),l,font=f,fill=WHITE,anchor='mm');y+=86
    c=[s for s in SUB if s[0]<=t<s[1]+.05]
    if c and len(c[-1][2])>5:
        f=F(SB,50);yy=1400 if y<1370 else y+30
        for l in coupe(c[-1][2],f,d,900)[:3]:d.text((W/2,yy),l,font=f,fill=(255,235,120),anchor='mm',stroke_width=3,stroke_fill=(8,12,28));yy+=62
    c=(mention+' · ' if mention else '')+('' if CRED[nom].startswith('Illustration') else 'Photo : ')+CRED[nom];d.text((40,H-320),c,font=ajuste(d,c,ME,26,840),fill=(210,210,210))
    return fr
def oct_(i):return image(i/FPS).tobytes()
if __name__=='__main__':
    if len(sys.argv)>2:
        ims=[image(float(t)).resize((432,768)) for t in sys.argv[2:]];p=Image.new('RGB',(432*len(ims),768))
        for i,x in enumerate(ims):p.paste(x,(432*i,0))
        p.save(ICI/'apercu.jpg');sys.exit()
    ts=CFG['swooshs'];mu=ICI/'muette.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',str(mu)],stdin=subprocess.PIPE)
    with get_context('fork').Pool(4) as pl:
        for b in pl.imap(oct_,range(int(DUREE*FPS)),chunksize=8):p.stdin.write(b)
    p.stdin.close();assert p.wait()==0
    # sons synthetises : impact grave au debut, souffle a chaque info
    f="[1:a]adelay=50|50[v];sine=f=52:d=0.9,afade=t=out:d=0.9:curve=exp,volume=1.6[h];"
    for j,t in enumerate(ts):
        ms=int(t*1000-250);f+=f"anoisesrc=d=0.5:c=pink:a=0.5:seed={j},bandpass=f=1400:w=1600,afade=t=in:d=0.28,afade=t=out:st=0.28:d=0.22,volume=0.45,adelay={ms}|{ms}[s{j}];"
    f+="[v][h]"+''.join(f'[s{j}]' for j in range(len(ts)))+f"amix=inputs={2+len(ts)}:normalize=0:duration=longest,apad,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(mu),'-i',str(ICI/'voix.mp3'),'-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',str(SORTIE)],check=True);print('ok')
