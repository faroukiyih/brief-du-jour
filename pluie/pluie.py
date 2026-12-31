"""pluie.py NUIT.png ECLAIR.png SORTIE_PREFIXE L|V SEGMENTS(ex c,f1,f2,f3) [images a tester]
Segments de 20 s en boucle, 30 i/s ; f* = meme pluie avec eclair a 5 s."""
import numpy as np,sys,subprocess,math
from PIL import Image,ImageFilter
from multiprocessing import get_context
A,B,PRE,FM,SEGS=sys.argv[1:6];TEST=[int(x) for x in sys.argv[6:]]
V=FM=='V';W,H=(1080,1920) if V else (1920,1080);FPS=30;T=20;N=FPS*T
rd=lambda p:np.asarray(Image.open(p).convert('RGB').resize((W,H)),np.float32)/255
nuit,ecl=rd(A),rd(B);R=np.random.default_rng(5)
flou=lambda a,r:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
lum=flou(nuit,45);lumE=flou(ecl,60)
# projection camera (meme reglage que cabane.py)
C=np.array([-1.9,-9.2,1.75]) if not V else np.array([-1.0,-8.6,1.45]);G=np.array([.25,0,1.85]) if not V else np.array([.1,0,2.1]);foc=(28 if not V else 33)/36*W
z=G-C;z=z/np.linalg.norm(z);x=np.cross(z,[0,0,1]);x/=np.linalg.norm(x);y=np.cross(x,z)
def pj(p):
    d=np.asarray(p,float)-C;k=d@z;return np.stack([W/2+foc*(d@x)/k,H/2-foc*(d@y)/k],-1)
# masque du toit + bruit d'eau qui ruisselle
q=pj([[-3.15,-2.05,2.44],[3.15,-2.05,2.44],[3.15,2.4,4.6],[-3.15,2.4,4.6]])
from PIL import ImageDraw
m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon([tuple(p) for p in q],fill=255);roof=np.asarray(m.filter(ImageFilter.GaussianBlur(1.2)),np.float32)/255
ys,xs=np.nonzero(roof>.5);ry0,ry1=ys.min(),ys.max()+1
bru=R.standard_normal((400,W)).astype(np.float32);bru=np.stack([np.convolve(bru[:,i],np.ones(14)/14,'same') for i in range(W)],1);bru/=bru.std()
BR=flou(np.clip(nuit[...,0:1]-nuit[...,2:3],0,1).repeat(3,2),3)[...,:1]*1.6;BR=np.clip(BR,0,1)   # part chaude (lampes)
# brume basse
def nz(s):
    a=Image.fromarray((R.random((s,s*2))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC);return np.asarray(a.filter(ImageFilter.GaussianBlur(30)),np.float32)/255-.5
br=[nz(5),nz(7),nz(9),nz(6)];yy=np.linspace(0,1,H)[:,None];hb=np.exp(-((yy-.62)/.2)**2).astype(np.float32)
# traits de pluie
def sprite(L,w,sl):
    im=Image.new('L',(int(abs(sl)*L)+w*4+6,L+4));d=ImageDraw.Draw(im);d.line((im.width-w*2-3,1,w*2+2,L+2) if sl else (im.width//2,1,im.width//2,L+2),fill=255,width=w)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(.55+w*.25)),np.float32)/255;t=np.linspace(0,1,a.shape[0])[:,None];return (a*np.sin(np.pi*np.clip(t,0,1))**.7).astype(np.float32)
sc=H/1080
COU=[(3400,28,1,.20,34),(1300,62,1,.36,72),(230,125,2,.30,150)]   # n,longueur,epaisseur,force,vitesse px/image
if V:COU=[(3400,36,1,.20,46),(1300,84,1,.34,100),(230,175,2,.28,210)]
part=[]
for n,L,w,f,v in COU:
    sp=[sprite(int(L*k),w,.055) for k in(.75,1,1.3)];per=int((H+2*L)/v)+2
    # chaque goutte : periode divisant N pour boucler ; position tiree a chaque passage
    cyc=max(1,round(N/per));p=N/cyc;ph=R.random(n)*p;X=R.random((cyc+1,n))*(W+60)-30;K=R.integers(0,3,n);I=f*R.uniform(.45,1.3,n);part.append((sp,p,cyc,ph,X,K,I,L,v))
# gouttes du bord du toit
nd=37;dx=np.linspace(-3.05,3.05,nd);dp=[(x,R.random(),int(R.integers(15,34))) for x in dx for _ in range(2)]
# eclats : toit et sol
sx=R.integers(0,W,(N,420));fl=[]
idx=R.integers(0,len(ys),(N,430));sol=int(H*(.80 if not V else .70))
def ajoute(a,s,x,y,k):
    h,w=s.shape;x,y=int(x),int(y);x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1>x0 and y1>y0:a[y0:y1,x0:x1]+=s[y0-y:y1-y,x0-x:x1-x]*k
def anneau(r,e):
    w=int(r*2+6);h=int(r*.6+6);Y,X=np.mgrid[:h,:w];d=np.hypot((X-w/2),(Y-h/2)/.28);return np.exp(-((d-r)/1.3)**2).astype(np.float32)*e
nr=70;RX=R.random((nr,40));RY=R.random((nr,40));RP=R.integers(0,12,nr)
ENV={'f1':[(0,1,.05),(.17,.6,.05),(.42,.8,.28)],'f2':[(0,.6,.06),(.3,1,.4)],'f3':[(0,.45,.3),(.75,.35,.35)]}
def eclair(seg,i):
    if seg not in ENV:return 0
    t=i/FPS-5;e=0
    for a,k,d in ENV[seg]:
        if t>=a:e=max(e,k*math.exp(-(t-a)/d)*min(1,(t-a)*FPS/1+.5))
    return e*.36
def image(seg,i):
    ph=2*math.pi*i/N;e=eclair(seg,i)
    b=nuit*(1+BR*(.030*math.sin(ph*7)+.022*math.sin(ph*13+1)+.016*math.sin(ph*29+2)))
    if e>.004:b=b*(1-e)+np.maximum(ecl,b)*e
    r=bru[(np.arange(ry0,ry1)*3-i*20)%400];o=b[ry0:ry1];b[ry0:ry1]=o*(1+(roof[ry0:ry1]*r*.13)[...,None])
    n=(br[0]*math.sin(ph)+br[1]*math.cos(ph)+br[2]*math.sin(2*ph+1)+br[3]*math.cos(ph+2))*hb
    b+=np.clip(.10+n*.34,0,1)[...,None]*hb[...,None]*np.array([.16,.22,.30],np.float32)*(.55+e*1.5)
    a=np.zeros((H,W),np.float32)
    for sp,p,cyc,h0,X,K,I,L,v in part:
        u=(i+h0)/p;c=u.astype(int)%cyc;y=(u%1)*p*v-1.5*L;xx=X[c,np.arange(len(h0))]-y*.055
        for j in np.nonzero(y<H)[0]:ajoute(a,sp[K[j]],xx[j],y[j],I[j])
    # le toit protege la terrasse : la pluie devant reste, plus legere
    col=lum*1.5+np.array([.16,.21,.28],np.float32)*.95+lumE*e*.9
    g=np.zeros((H,W),np.float32)
    for x0,f0,P in dp:
        P=N//max(1,round(N/P));t=((i+f0*P)%P)/FPS;zz=2.42-4.9*t*t
        if zz<-.02:continue
        p0,p1=pj([[x0,-2.07,zz],[x0,-2.07,min(2.42,zz+.03+4.9*t*.03)]]);L=max(2,int(p1[1]-p0[1])*-1);s=sprite(max(3,L),1+(V*1),0);ajoute(g,s,p0[0]-s.shape[1]/2,p1[1],.55)
    k=idx[i];s1=np.array([[.25,.5,.25],[.5,1,.5]],np.float32)
    for j,q0 in enumerate(k):ajoute(g,s1,xs[q0],ys[q0]-1,.20+.25*((j*7919)%10)/10)
    # rebonds au sol et ronds dans les flaques
    for j in range(260):ajoute(g,s1,sx[i,j],sol+((sx[i,-j-1]*7919)%997)/997*(H-sol),.22)
    for j in range(nr):
        per=12;c=((i+RP[j])//per)%40;t=((i+RP[j])%per)/per;yv=RY[j,c]*5-7.4;xw=1.0+.35*math.sin(yv*.5)+(RX[j,c]-.5)*1.7;p0=pj([xw,yv,-.06]);dep=(np.array([xw,yv,-.06])-C)@z
        if dep<.6 or p0[1]>H:continue
        s=anneau(max(2,(.02+.09*t)*foc/dep),.32*(1-t));ajoute(g,s,p0[0]-s.shape[1]/2,p0[1]-s.shape[0]/2,1)
    b=b+(a[...,None]+g[...,None]*1.1)*col
    return (np.clip(b,0,1)*255+.5).astype(np.uint8)
def job(x):return image(*x).tobytes()
if TEST:
    for t in TEST:Image.fromarray(image(SEGS.split(',')[0],t)).save(f'{PRE}-{t}.png')
    sys.exit()
with get_context('fork').Pool(4) as pl:
    for sg in SEGS.split(','):
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-profile:v','high','-b:v','2300k','-maxrate','4000k','-bufsize','8000k','-g','120','-flags','+cgop','-pix_fmt','yuv420p','-video_track_timescale','30000',f'{PRE}-{sg}.mp4'],stdin=subprocess.PIPE)
        for f in pl.imap(job,((sg,i) for i in range(N)),chunksize=4):p.stdin.write(f)
        p.stdin.close();assert p.wait()==0;print(sg,'ok',flush=True)
