"""Le Brief du Jour - video longue 1920x1080 + miniature 1280x720.
python3 rendu_long.py DOSSIER [t ...]  (temps = apercu.jpg)
Lit DOSSIER/config.json, voix.mp3, sous-titres.srt, images/*.jpg + *.credit
config : {"sortie":"nom.mp4","scenes":[[debut,image|null,"ETIQUETTE","TITRE","mention"],...],
          "miniature":{"images":["a","b"],"titre":"2 A 4 MOTS","badge":"Texte court"}}   image null = carte de fin"""
import json,re,subprocess,sys
from pathlib import Path
from multiprocessing import get_context
from PIL import Image,ImageDraw,ImageFont,ImageFilter
KIT=Path(__file__).parent;ICI=KIT/sys.argv[1];CFG=json.loads((ICI/'config.json').read_text())
W,H,FPS=1920,1080,30;NAVY=(12,18,38);RED=(230,40,50);WHITE=(255,255,255);GREY=(190,200,220)
TI,SB,BO,ME=[str(KIT/'fonts'/f'{n}.ttf') for n in('titre','semi','bold','med')]
F=lambda p,s:ImageFont.truetype(p,s)
def srt(p):
    o=[]
    for b in p.read_text().strip().split('\n\n'):
        l=b.splitlines();t=re.findall(r'(\d+):(\d+):(\d+),(\d+)',l[1])
        s=[int(h)*3600+int(m)*60+int(x)+int(ms)/1000 for h,m,x,ms in t];o.append((s[0],s[1],' '.join(l[2:])))
    return o
SUB=srt(ICI/'sous-titres.srt')
DUREE=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(ICI/'voix.mp3')]))+1
SEG=CFG['scenes'];FINS=[s[0] for s in SEG[1:]]+[1e9];BW,BH=int(W*1.1),int(H*1.1);IM={};CRED={}
def couvre(i,w,h,fx=.5,fy=.3):
    r=max(w/i.width,h/i.height);i=i.resize((int(i.width*r)+1,int(i.height*r)+1),Image.LANCZOS)
    x=int((i.width-w)*fx);y=int((i.height-h)*fy);return i.crop((x,y,x+w,y+h))
OMB=Image.new('L',(480,270))
for y in range(270):
    for x in range(480):
        b=(270-y)*4;g=x*4;OMB.putpixel((x,y),int(max(225*(1-b/380)**1.3 if b<380 else 0,205*(1-g/1100)**1.2 if g<1100 else 0,120*(1-y*4/160) if y*4<160 else 0)))
OMB=OMB.resize((W,H),Image.BICUBIC);FOND=Image.new('RGB',(W,H),(8,12,28))
for s in SEG:
    n=s[1]
    if not n or n in IM: continue
    im=Image.open(ICI/'images'/f'{n}.jpg').convert('RGB');b=couvre(im,BW,BH)
    if im.width/im.height<1.4:
        b=b.filter(ImageFilter.GaussianBlur(45)).point(lambda v:int(v*.55));fw=int(im.width*BH/im.height)
        b.paste(im.resize((fw,BH),Image.LANCZOS),((BW-fw)//2+240,0))
    IM[n]=b;CRED[n]=(ICI/'images'/f'{n}.credit').read_text().strip()
def logo(s):
    k=4;S=s*k;i=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(i)
    d.ellipse((0,0,S-1,S-1),fill=NAVY);d.ellipse((S*.06,S*.06,S*.94,S*.94),outline=RED,width=int(S*.025))
    d.text((S/2,S*.42),'BRIEF',font=F(TI,int(S*.34)),fill=WHITE,anchor='mm')
    d.rounded_rectangle((S*.25,S*.6,S*.75,S*.75),int(S*.02),fill=RED);d.text((S/2,S*.675),'DU JOUR',font=F(BO,int(S*.105)),fill=WHITE,anchor='mm')
    return i.resize((s,s),Image.LANCZOS)
L1,L2=logo(110),logo(280)
def coupe(t,f,d,m):
    L,c=[],''
    for x in t.split(' '):
        z=(c+' '+x).strip()
        if d.textlength(z,font=f)>m and c:L.append(c);c=x
        else:c=z
    return L+[c]
def image(t):
    i=max(j for j,s in enumerate(SEG) if s[0]<=t);a,nom,et,titre,mention=SEG[i];k=t-a
    if not nom:
        fr=Image.new('RGB',(W,H),NAVY);d=ImageDraw.Draw(fr);fr.paste(L2,((W-280)//2,210),L2)
        d.text((W/2,610),'ABONNE-TOI AU BRIEF DU JOUR',font=F(TI,130),fill=WHITE,anchor='mm');d.text((W/2,725),"l'essentiel de l'actu, chaque jour",font=F(SB,54),fill=GREY,anchor='mm');return fr
    z=1+.07*min(1,k/max(1,min(FINS[i],DUREE)-a));cw,ch=BW/z,BH/z;x=(BW-cw)*(.3 if i%2 else .7);y=(BH-ch)/2
    fr=Image.composite(FOND,IM[nom].resize((W,H),Image.BILINEAR,box=(x,y,x+cw,y+ch)),OMB);d=ImageDraw.Draw(fr,'RGBA')
    fr.paste(L1,(50,40),L1);d.text((180,95),'LE BRIEF DU JOUR',font=F(TI,60),fill=WHITE,anchor='lm')
    p=min(1,k/.35);x0=int(80-60*(1-p));A=int(255*p)
    f=F(BO,42);w=d.textlength(et,font=f);d.rounded_rectangle((x0-18,358,x0+w+18,426),12,fill=RED+(int(240*p),));d.text((x0,392),et,font=f,fill=WHITE+(A,),anchor='lm')
    f=F(TI,112);y=500
    for l in coupe(titre,f,d,760):d.text((x0,y),l,font=f,fill=WHITE+(A,),anchor='lm',stroke_width=2,stroke_fill=(8,12,28,A));y+=104
    c=[s for s in SUB if s[0]<=t<s[1]+.05]
    if c:
        f=F(SB,46);L=coupe(c[-1][2],f,d,1500)[:2];y=H-58-58*(len(L)-1)
        for l in L:d.text((W/2,y),l,font=f,fill=(255,235,120),anchor='mm',stroke_width=3,stroke_fill=(8,12,28));y+=58
    c=(mention+' · ' if mention else '')+('' if CRED[nom].startswith('Illustration') else 'Photo : ')+CRED[nom];f=F(ME,22);w=d.textlength(c,font=f)
    d.rectangle((W-42-w,34,W-18,72),fill=(8,12,28,150));d.text((W-30,53),c,font=f,fill=(215,215,215),anchor='rm')
    return fr
def miniature():
    m=CFG['miniature'];n=m['images'];g=8;w=(1280-g*(len(n)-1))//len(n);o=Image.new('RGB',(1280,720),NAVY);d=ImageDraw.Draw(o)
    for i,k in enumerate(n):
        x=i*(w+g);o.paste(couvre(Image.open(ICI/'images'/f'{k}.jpg').convert('RGB'),w if i<len(n)-1 else 1280-x,480,.5,.15),(x,0))
        if i:d.rectangle((x-g,0,x-1,480),fill=RED)
    s=165
    while d.textlength(m['titre'],font=F(TI,s))>1220:s-=4
    d.text((640,563),m['titre'],font=F(TI,s),fill=WHITE,anchor='mm')
    f=F(BO,42);w=d.textlength(m['badge'],font=f)/2+26;d.rounded_rectangle((640-w,644,640+w,708),12,fill=RED);d.text((640,676),m['badge'],font=f,fill=WHITE,anchor='mm')
    o.save(ICI/'miniature.jpg',quality=92)
def oct_(i):return image(i/FPS).tobytes()
if __name__=='__main__':
    if 'miniature' in CFG:miniature()
    if len(sys.argv)>2:
        T=sys.argv[2:];p=Image.new('RGB',(1280,360*((len(T)+1)//2)))
        for i,t in enumerate(T):p.paste(image(float(t)).resize((640,360)),(640*(i%2),360*(i//2)))
        p.save(ICI/'apercu.jpg');sys.exit()
    mu=ICI/'muette.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-maxrate','2000k','-bufsize','4000k','-pix_fmt','yuv420p',str(mu)],stdin=subprocess.PIPE)
    with get_context('fork').Pool(4) as pl:
        for b in pl.imap(oct_,range(int(DUREE*FPS)),chunksize=8):p.stdin.write(b)
    p.stdin.close();assert p.wait()==0
    ts=[s[0] for s in SEG[1:]];f="[1:a]adelay=50|50[v];sine=f=52:d=0.9,afade=t=out:d=0.9:curve=exp,volume=1.5[h];"
    for j,t in enumerate(ts):
        ms=int(t*1000-250);f+=f"anoisesrc=d=0.5:c=pink:a=0.5:seed={j},bandpass=f=1400:w=1600,afade=t=in:d=0.28,afade=t=out:st=0.28:d=0.22,volume=0.28,adelay={ms}|{ms}[s{j}];"
    f+="[v][h]"+''.join(f'[s{j}]' for j in range(len(ts)))+f"amix=inputs={2+len(ts)}:normalize=0:duration=longest,apad,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(mu),'-i',str(ICI/'voix.mp3'),'-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-ar','48000','-shortest','-movflags','+faststart',str(ICI/CFG['sortie'])],check=True);print('ok',ICI/CFG['sortie'])
