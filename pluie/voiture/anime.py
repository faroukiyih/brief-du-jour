"""Dormeuse en voiture : anime.py SCENE.png PREFIXE L|V SEGMENTS(c,f1,f2,f3) [images a tester]. Boucles de 20 s, 30 i/s, eclair a 5 s."""
import numpy as np,cv2,sys,math,subprocess
from multiprocessing import get_context
cv2.setNumThreads(1)
SRC,PRE,FM,SEGS=sys.argv[1:5];TEST=[int(x) for x in sys.argv[5:]];V=FM=='V'
W,H=(1080,1920) if V else (1920,1080);FPS=30;N=600
X0,Y0,CW=(478,0,432) if V else (0,6,1344);K=W/CW
P=lambda x,y:((x-X0)*K,(y-Y0)*K)
R=np.random.default_rng(12)
im=cv2.imread(SRC)[...,::-1].astype(np.float32)/255
M=np.float32([[K,0,-X0*K],[0,K,-Y0*K]])
im=np.clip(cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE),0,1)
b=cv2.GaussianBlur(im,(0,0),2.2);im=np.clip(im+(im-b)*.45,0,1)
def masque(pts,f):
    m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[np.int32([P(*p) for p in pts])],1);return cv2.GaussianBlur(m,(0,0),f*K)
G=masque([(-9,-20),(440,-20),(480,2),(545,20),(600,42),(655,76),(690,108),(686,190),(668,306),(-9,357)],2.2)
A=masque([(940,75),(1360,34),(1360,246),(1204,244),(1200,205),(1140,168),(992,168)],3)
yy,xx=np.mgrid[:H,:W].astype(np.float32);sx,sy=xx/K+X0,yy/K+Y0
# respiration : couverture et epaules, un peu la tete
RE=(np.exp(-(((sx-800)/330)**2+((sy-640)/210)**2))*(1-G)).astype(np.float32)
TE=(np.exp(-(((sx-800)/150)**2+((sy-290)/170)**2))*(1-G)).astype(np.float32)*.22
# vitre : fond flou (dehors) et relief d'eau
ys,xs=np.nonzero(G>.02);gx1,gy1=xs.max()+1,ys.max()+1;win=im[:gy1,:gx1];dehors=cv2.GaussianBlur(win,(0,0),9*K);g=G[:gy1,:gx1]
def goutte(r,all=1.25):
    h,w=int(r*2*all+6),int(r*2+6);Y,X=np.mgrid[:h,:w].astype(np.float32);d=((X-w/2)/r)**2+((Y-h/2)/(r*all))**2;return np.sqrt(np.clip(1-d,0,1)).astype(np.float32)
GW,GH=gx1,gy1
ng=int(95*(1 if not V else .55));DR=[]
for i in range(ng):
    r=K*R.uniform(1.3,3.4);deb=R.uniform(0,N);dur=R.uniform(70,330)*(1 if r>K*2 else 1.5);dur=min(dur,N-60)
    n=40;v=R.gamma(.55,1,n)+.04;pos=np.r_[0,np.cumsum(v)/v.sum()]                   # avance par a-coups
    DR.append((r,deb,dur,pos,R.uniform(-5,GW+5),R.uniform(1,3)*K,R.uniform(0,6),R.uniform(-.1,.45)*GH,goutte(r)))
ni=int(1500*(1 if not V else .6));IX=R.integers(0,GW,ni);IY=R.integers(0,GH,ni);IT=R.uniform(0,N,ni);ID=R.uniform(25,150,ni);IR=[goutte(K*q,1.05) for q in (.55,.8,1.1,1.5)];IK=R.choice(4,ni,p=[.45,.33,.17,.05])
def pose(a,s,x,y,k):
    h,w=s.shape;x=int(round(x-w/2));y=int(round(y-h/2));x0,y0=max(0,x),max(0,y);x1,y1=min(a.shape[1],x+w),min(a.shape[0],y+h)
    if x1>x0 and y1>y0:np.maximum(a[y0:y1,x0:x1],s[y0-y:y1-y,x0-x:x1-x]*k,out=a[y0:y1,x0:x1])
# pluie dehors : bruit etire qui tombe, deux plans, en boucle
def rideau(l,s):
    q=R.standard_normal((GH*2,GW)).astype(np.float32);f=np.fft.rfft2(q);fy=np.fft.fftfreq(q.shape[0])[:,None];fx=np.fft.rfftfreq(GW)[None];q=np.fft.irfft2(f*np.exp(-(fy*l)**2*20-(fx*s)**2*20),q.shape);return np.clip(q/q.std()-1.0,0,3).astype(np.float32)
RI=[(rideau(30*K,.8*K),8),(rideau(50*K,1.2*K),12)]
def noeud(s):
    a=cv2.resize(R.random((s,s*2)).astype(np.float32),(GW,GH),interpolation=cv2.INTER_CUBIC);return a-.5
NB=[noeud(6) for _ in range(4)]
ENV={'f1':[(0,1,.06),(.17,.55,.06),(.42,.85,.3)],'f2':[(0,.6,.07),(.3,1,.42)],'f3':[(0,.5,.3),(.75,.4,.35)]}
def eclair(seg,i):
    t=i/FPS-5;e=0
    for a,k,d in ENV.get(seg,[]):
        if t>=a:e=max(e,k*math.exp(-(t-a)/d))
    return e
# lumiere d'eclair : vient de la vitre de gauche
LU=np.clip(1.15-np.hypot((sx-330)/1000,(sy-200)/760),0.05,1)[...,None]
BL=cv2.GaussianBlur(im,(0,0),1.2*K)
chaud=np.clip(BL[...,0]-BL[...,2]*.8,0,1)[...,None]
grain=[R.standard_normal((H,W,1)).astype(np.float32)*.0085 for _ in range(7)]
def image(seg,i):
    ph=2*math.pi*i/N;e=eclair(seg,i)
    br=math.sin(ph*4)*.5+.5;br=br*br*(3-2*br)
    a=cv2.remap(im,xx,yy+(RE*1.9+TE*1.2)*K*br,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    sc=1+.05*math.sin(ph*9)*np.sin(sx/37)+.035*math.sin(ph*17+1)*np.cos(sx/23)
    a=a*(1+A[...,None]*(sc[...,None]-1)*1.6)
    # relief d'eau
    h=np.zeros((GH,GW),np.float32);tr=np.zeros((GH,GW),np.float32)
    u=((i-IT)%N)/ID
    for j in np.nonzero(u<1)[0]:pose(h,IR[IK[j]],IX[j],IY[j]+max(0,u[j]-.6)*3*K,min(1,(1-u[j])*2.5)*.8)
    for r,deb,dur,pos,x,am,p0,y0,s in DR:
        t=((i-deb)%N)/dur
        if t>=1.25:continue
        q=min(t,1)*40;k=min(int(q),39);yp=y0+(pos[k]+(pos[k+1]-pos[k])*(q-k))*(GH*1.06-y0)
        fx=lambda y:x+am*math.sin(y/(23*K)+p0)+am*.4*math.sin(y/(7*K)+p0*2)
        f=1 if t<1 else max(0,1-(t-1)*4)
        for m in range(0,26):                                        # trainee
            yt=yp-m*r*1.1
            if yt<y0-4:break
            cv2.line(tr,(int(fx(yt)),int(yt)),(int(fx(yt-r*1.1)),int(yt-r*1.1)),float(.5*f*(1-m/26)),max(1,int(r*.95)),cv2.LINE_AA)
        if t<1:pose(h,s,fx(yp),yp,1)
    tr=cv2.GaussianBlur(tr,(0,0),.7*K);z=h*2.0+tr*.9;z=cv2.GaussianBlur(z,(0,0),.33*K)
    gx=cv2.Sobel(z,cv2.CV_32F,1,0,ksize=3)/8*K;gy=cv2.Sobel(z,cv2.CV_32F,0,1,ksize=3)/8*K
    n=sum(q*f for q,f in zip(NB,(math.sin(ph),math.cos(ph),math.sin(2*ph+1),math.cos(3*ph))))
    w=a[:gy1,:gx1];mx,my=xx[:gy1,:gx1]+gx*7*K+n*1.5*K,yy[:gy1,:gx1]+gy*7*K
    fond=cv2.remap(w,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    eau=np.clip(tr*1.0+(h>.02)*.75,0,.85)[...,None];lent=cv2.remap(dehors,xx[:gy1,:gx1]-gx*30*K,yy[:gy1,:gx1]-gy*30*K,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    o=fond*(1-eau)+lent*1.12*eau
    sp=np.clip(-gy*.9-gx*.35,0,1)**1.3;om=np.clip(gy*.8,0,.5)
    o=o*(1-om[...,None]*.8)+sp[...,None]*(dehors*1.5+np.array([.13,.20,.38],np.float32))*1.15
    pl=sum(np.roll(q,int(i*c*q.shape[0]/N)%q.shape[0],0)[:GH] for q,c in RI)
    o=o+pl[...,None]*(dehors*.16+np.array([.006,.010,.020],np.float32))
    o=o*(1+.10*n[...,None]*2)
    a[:gy1,:gx1]=a[:gy1,:gx1]*(1-g[...,None])+o*g[...,None]
    if e>.004:
        gf=np.clip(a,0,1)**.62;gris=gf.mean(2,keepdims=True);ec=(gf*.45+gris*.55)*np.array([.80,.92,1.12],np.float32)
        kk=e*LU*(.42+.28*G[...,None]+.15*A[...,None]);a=a*(1-kk)+ec*kk+G[...,None]*e*np.array([.05,.07,.11],np.float32)
    a=a+np.roll(grain[i%7],(i*37%H,i*91%W),(0,1))
    return (np.clip(a,0,1)*255+.5).astype(np.uint8)
def job(x):return image(*x).tobytes()
if TEST:
    import time
    for t in TEST:
        q=time.time();cv2.imwrite(f'{PRE}-{t}.png',image(SEGS.split(',')[0],t)[...,::-1]);print(t,round(time.time()-q,2))
    sys.exit()
with get_context('fork').Pool(4) as pl:
    for sg in SEGS.split(','):
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-profile:v','high','-b:v','6000k' if V else '1700k','-maxrate','9000k' if V else '3000k','-bufsize','6000k','-g','120','-flags','+cgop','-pix_fmt','yuv420p','-video_track_timescale','30000',f'{PRE}-{sg}.mp4'],stdin=subprocess.PIPE)
        for f in pl.imap(job,((sg,i) for i in range(N)),chunksize=4):p.stdin.write(f)
        p.stdin.close();assert p.wait()==0;print(sg,'ok',flush=True)
