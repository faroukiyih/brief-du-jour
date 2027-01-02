# python montage_ep1.py IMAGES SORTIE [t…|-1] : épisode 1 en style anime (caméra, lumière, poussière, impacts)
import json,sys,subprocess,math,random,numpy as np
from functools import lru_cache
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
I,O=sys.argv[1]+'/',sys.argv[2]+'/';W,H,F=1080,1920,24;J=json.load(open('ep1/temps.json'));D=J['dur'];FT='../fonts/';m=J['E']['mots']
# (début, image, centre x,y, zoom début, zoom fin, secousse)
P=[(0,'couloir',.5,.45,1.0,1.18,0),(3.25,'couloir',.45,.72,1.9,2.0,14),(4.25,'pieds',.5,.4,1.05,1.2,0),(5.85,'lumiere',.45,.4,1.0,1.12,0),(7.3,'yaourt',.5,.5,1.0,1.45,0),(9.25,'lumiere',.42,.3,1.7,1.95,0),
(10.1,'porte',.5,.5,1.0,1.12,0),(10.62,'porte',.5,.2,1.7,1.85,0),(11.41,'surpris',.55,.35,1.05,1.15,9),(13.6,'mere1',.5,.5,1.0,1.12,0),(14.75,'innocent',.5,.4,1.0,1.2,0),(16.61,'yeux',.5,.5,1.0,1.03,0),(m[1],'yeux',.55,.5,1.25,1.28,5),(m[2],'yeux',.6,.45,1.55,1.6,9),
(19.2,'contente',.5,.4,1.0,1.15,0),(22.57,'vide',.5,.45,1.0,1.06,0),(23.07,'vide',.55,.3,1.45,1.7,0),(24.25,'mot',.5,.55,1.0,1.1,0),(25.3,'mot',.55,.78,1.5,1.75,0),(27.71,'cri',.44,.72,1.75,1.9,12),(28.2,'DUO',.5,.45,1.05,1.15,14),(29.23,'papa',.45,.45,1.0,1.1,0),(30.05,'papa',.38,.3,1.35,1.7,0)]
CO={'nino':(255,92,80),'maman':(255,206,84),'papa':(120,190,255)}
fo=lru_cache(None)(lambda n,z:ImageFont.truetype(FT+n,z))
cl=lambda x:min(max(x,0),1);ez=lambda x:1-(1-cl(x))**3
@lru_cache(4)
def img(k):
    a=Image.open(I+k+'.png').convert('RGB')
    if k=='mot':
        t=Image.new('RGBA',(900,700),0);d=ImageDraw.Draw(t)
        for y,s in((330,'Merci,'),(430,'il était très bon.'),(560,'Papa')):d.text((70 if s!='Papa' else 560,y),s,font=fo('semi.ttf',100),fill=(52,40,90,235))
        q=[(447,785),(832,927),(510,1073),(115,892)];s=[(0,0),(900,0),(900,700),(0,700)];A=[];B=[]
        for (x,y),(u,v) in zip(q,s):A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
        t=t.transform(a.size,Image.PERSPECTIVE,np.linalg.solve(np.array(A,float),np.array(B,float)),Image.BICUBIC);a.paste(t,(0,0),t)
    if k=='yaourt':
        q=np.asarray(a).astype(float);g=q.mean(2,keepdims=True);o=np.clip((q[...,:1]-q[...,2:])/160,0,1);c=255*(np.clip(g/255,0,1)**.45)*np.array([1.06,.97,.70]);a=Image.fromarray(np.clip(q*(1-o*.85)+c*o*.85,0,255).astype('uint8'))
    a=a.resize((a.width*2,a.height*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2));return a
def vue(a,w,h,x,y,z):
    s=max(w/a.width,h/a.height)*z;cw,ch=w/s,h/s;X=min(max(x*a.width-cw/2,0),a.width-cw);Y=min(max(y*a.height-ch/2,0),a.height-ch);return a.transform((w,h),Image.AFFINE,(cw/w,0,X,0,ch/h,Y),Image.BICUBIC)
R=random.Random(4);PO=[(R.random(),R.random(),R.uniform(3,9),R.uniform(.01,.04),R.random()*6) for _ in range(46)]
def poussiere(t):
    a=Image.new('L',(W//4,H//4));d=ImageDraw.Draw(a)
    for x,y,r,v,f in PO:
        X=((x+.02*math.sin(t*.7+f))%1)*W/4;Y=((y-v*t)%1)*H/4;d.ellipse((X-r/4,Y-r/4,X+r/4,Y+r/4),fill=int(120+110*math.sin(t*1.3+f)))
    return a.filter(ImageFilter.GaussianBlur(1)).resize((W,H),Image.BICUBIC)
def impact(im,s,x,y,z,c,k,rot=-7):
    L=Image.new('RGBA',(W,H),0);d=ImageDraw.Draw(L);d.text((x,y),s,font=fo('titre.ttf',int(z*(1.5-.5*ez(k)))),fill=c+(255,),anchor='mm',stroke_width=16,stroke_fill=(10,8,20,255));L=L.rotate(rot,center=(x,y),resample=Image.BICUBIC);im.paste(L,(0,0),L)
def lignes(im,n,c=(255,255,255)):
    r=random.Random(n//2);L=Image.new('RGBA',(W,H),0);d=ImageDraw.Draw(L)
    for _ in range(46):
        a=r.random()*6.283;q=r.uniform(620,820);b=a+r.uniform(.008,.03);e=1500;d.polygon([(W/2+q*math.cos(a),H*.42+q*1.25*math.sin(a)),(W/2+e*math.cos(a),H*.42+e*math.sin(a)),(W/2+e*math.cos(b),H*.42+e*math.sin(b))],fill=c+(150,))
    im.paste(L,(0,0),L)
def image(n):
    t=n/F;i=max(j for j,p in enumerate(P) if p[0]<=t+.001);a,k,x,y,z0,z1,sec=P[i];b=P[i+1][0] if i+1<len(P) else D;u=cl((t-a)/(b-a));z=z0+(z1-z0)*(u if b-a<2 else u*u*(3-2*u));am=sec*math.exp(-(t-a)*(3 if sec>10 else 1.2));r=random.Random(n);dx,dy=r.uniform(-am,am)/W,r.uniform(-am,am)/H
    if sec:z=max(z,1.05)
    if k=='DUO':
        im=vue(img('cri'),W,H,.44+dx,.55,1.6*z);q=vue(img('cri_m'),W,H,.5-dx,.62,z);s=int(W*.9*(1-ez((t-a)/.15)));M=Image.new('L',(W,H));ImageDraw.Draw(M).polygon([(s,0),(W+s,0),(W+s,H*.44),(s,H*.56)],fill=255);im.paste(q,(0,0),M);ImageDraw.Draw(im).line([(s,H*.56),(W+s,H*.44)],fill=(255,255,255),width=14)
    else:im=vue(img(k),W,H,x+dx,y+dy,z)
    lum=1
    if k=='lumiere' and t<7:lum=.18+.82*ez((t-6.35)/.35)
    elif k in('couloir','pieds'):lum=.92+.05*math.sin(t*2)
    else:lum=1+.02*math.sin(t*9)+.015*math.sin(t*23)
    if abs(lum-1)>.004:im=ImageEnhance.Brightness(im).enhance(lum)
    im.paste((255,236,190) if k not in('couloir','pieds') else (190,215,255),(0,0),poussiere(t).point(lambda v:int(v*.55)))
    if k=='surpris' or k in('cri','DUO'):lignes(im,n)
    if 3.33<=t<4.25:impact(im,'CRAC !',560,620,330,(255,230,90),(t-3.33)/.12)
    if 10.1<=t<10.62:impact(im,'CLIC',540,1330,230,(255,255,255),(t-10.1)/.1,5)
    for j,s in enumerate(('POSE.','CE.','YAOURT.')):
        if m[j]<=t<(m[j+1] if j<2 else 19.2):impact(im,s,540,430,(300,380,330)[j],(255,70,60),(t-m[j])/.12,(-4,4,-3)[j])
    fin=t>=31.69
    if fin:
        im=ImageEnhance.Brightness(im).enhance(1-.45*cl((t-31.69)/.3));impact(im,'C’ÉTAIT',540,1180,300,(255,255,255),(t-31.69)/.15,-4);impact(im,'PAS MOI',540,1450,330,(255,206,84),(t-31.9)/.15,-4) if t>=31.9 else 0
    else:
        for l in J['L']:
            if l['a']-.03<=t<l['b']+.18 and l['k']!='m3':
                f=fo('bold.ttf',74);w=l['t'].replace(' !','\u00a0!').replace(' ?','\u00a0?').replace(' :','\u00a0:').replace('« ','«\u00a0').replace(' »','\u00a0»').split(' ');Z=[''];
                for o in w:
                    if f.getlength((Z[-1]+' '+o).strip())>W-170:Z.append(o)
                    else:Z[-1]=(Z[-1]+' '+o).strip()
                d=ImageDraw.Draw(im)
                for j,s in enumerate(Z):d.text((W/2,(300 if k=='mot' else 1410)+(j-(len(Z)-1)/2)*88),s,font=f,fill=CO[l['q']] if len(l['t'])<12 else (255,255,255),anchor='mm',stroke_width=8,stroke_fill=(12,8,24))
    g=0
    for c in(6.35,10.1,27.71):
        if 0<=t-c<.25:g=max(g,.8*(1-(t-c)/.25))
    if g:im=Image.blend(im,Image.new('RGB',(W,H),(255,246,222)),g)
    return im
def seg(a):
    i,x,y=a;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-threads','1','-preset','fast','-crf','17','-pix_fmt','yuv420p',f'{O}s{i}.mp4'],stdin=subprocess.PIPE)
    for n in range(x,y):p.stdin.write(image(n).tobytes())
    p.stdin.close();p.wait()
if __name__=='__main__':
    ts=[float(x) for x in sys.argv[3:]]
    if ts==[-1]:ts=[p[0]+.45*((P[i+1][0] if i+1<len(P) else D)-p[0]) for i,p in enumerate(P)]+[33]
    with Pool(4) as p:
        if ts:
            R=p.map(image,[int(t*F) for t in ts]);s=Image.new('RGB',(8*270,-(-len(R)//8)*480));[s.paste(r.resize((270,480)),(i%8*270,i//8*480)) for i,r in enumerate(R)];s.save(O+'ap.jpg')
        else:
            N=int(D*F);p.map(seg,[(i,N*i//4,N*(i+1)//4) for i in range(4)]);open(O+'l.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(4)))
            subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',O+'l.txt','-i','ep1/audio.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'episode.mp4'])
