# python anim.py NOM L H SORTIE.mp4 [n_images] : boucle parfaite de 30 s
import numpy as np,sys,subprocess
from multiprocessing import Pool
from PIL import Image
from scipy.ndimage import gaussian_filter as G
import comp
n=sys.argv[1];W,H=int(sys.argv[2]),int(sys.argv[3]);N=900;L=comp.L;q=W/1920 if W>H else W/1080
gl=lambda x,s:np.stack([G(x[...,i],s*q) for i in range(3)],-1).astype(np.float32)
M=24;bg=comp.nebuleuse(W+2*M,H+2*M).astype(np.float32);dr,ce,co=L('drap'),L('cerveau'),L('corps');ca=ce[...,3:];ba=co[...,3:]
base=dr[...,:3]**1.35*dr[...,3:]*.55
cb=(ce[...,:3]**2.5*np.array([1,.5,.82])*ca).astype(np.float32);cg=(co[...,:3]**1.9*np.array([.55,.85,1.1])*ba*.62).astype(np.float32)
bord=np.clip(ba[...,0]-G(ba[...,0],5*q),0,1)[...,None]*np.array([.35,.95,1.3])*1.5;cg=(cg+bord*.8).astype(np.float32)
Gb=gl(cb,10)*.4+gl(cb,60)*.95;Gc=gl(cg,5)*.35+gl(cg,40)*.35
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);m=ca[...,0]>.5;CX,CY=xx[m].mean(),yy[m].mean();D=np.hypot(xx-CX,yy-CY)/q
rs=np.random.RandomState(3);E=rs.rand(70,6)
mult=((1-dr[...,3:])*(1-.35*ba)*(1-.92*ca)).astype(np.float32);b2=base*(1-.35*ba)*(1-.92*ca);phi=G(rs.randn(H+2*M,W+2*M),18*q);phi=(phi/phi.std()*2.2).astype(np.float32);et=np.clip((bg.min(-1)-G(bg.min(-1),9*q))*5,0,1)[...,None].astype(np.float32)
def im(f):
    t=f/N*2*np.pi;r=.5-.5*np.cos(3*t)   # respiration : 10 s
    dx=M+M*.9*np.sin(t);dy=M+M*.4*np.sin(t+1);x0,y0=int(dx),int(dy);a,b=dx-x0,dy-y0
    cr=lambda A,x,y:A[y:y+H,x:x+W]
    sc=bg
    s=(cr(sc,x0,y0)*(1-a)+cr(sc,min(x0+1,2*M),y0)*a)*(1-b)+(cr(sc,x0,min(y0+1,2*M))*(1-a)+cr(sc,min(x0+1,2*M),min(y0+1,2*M))*a)*b
    tw=1+.35*np.sin(6*t+cr(phi,M,M)*3);s=s*(1+(tw[...,None]-1)*cr(et,int(dx+.5),int(dy+.5)))
    o=s*mult+b2
    on=(D/1150-(f/N*3)%1+1)%1;w=np.exp(-((on-.5)/.11)**2)*np.exp(-D/900)       # onde qui part du cerveau
    ac=.5+.5*np.sin(D*.035-9*t+cr(phi,M,M)*2)
    o+=cb*(.72+.30*r+.42*ac[...,None]*(.6+.4*r))+Gb*(.55+.75*r)+cg*(1-.55*ca)*(.85+.15*r+.85*w[...,None])+Gc*(.75+.35*r+.6*w[...,None])
    for e in E:
        k=(f/N*(1+int(e[2]*2))+e[3])%1;X=(.05+.95*e[0])*W+np.sin(t*2+e[4]*6)*14*q;Y=H*(1.0-.95*k)-H*.05*e[1];al=np.sin(k*np.pi)**1.5*(.25+.5*e[5]);R=(1.3+2.6*e[1])*q;z=int(R*5)+1;u,v=int(X),int(Y)
        if z<u<W-z and z<v<H-z:
            d=np.exp(-((xx[v-z:v+z,u-z:u+z]-X)**2+(yy[v-z:v+z,u-z:u+z]-Y)**2)/(2*R*R));o[v-z:v+z,u-z:u+z]+=d[...,None]*al*np.array([.5,.85,1.2])
    vig=1-.38*(((xx/W-.5)*1.25)**2+((yy/H-.5)*1.25)**2)
    o=1-np.exp(-np.clip(o,0,9)*1.25*vig[...,None]);return (np.clip(o*255+np.random.RandomState(f).rand(H,W,1)-.5,0,255)+.5).clip(0,255).astype(np.uint8).tobytes()
if __name__=='__main__':
    k=int(sys.argv[5]) if len(sys.argv)>5 else 0
    if k: Image.frombytes('RGB',(W,H),im(k)).save(sys.argv[4]);sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','23','-maxrate','3200k','-bufsize','6400k','-g','60','-bf','2','-pix_fmt','yuv420p','-threads','2',sys.argv[4]],stdin=subprocess.PIPE)
    with Pool(4) as po:
        for i,b in enumerate(po.imap(im,range(N),4)):
            p.stdin.write(b)
            if i%100==0:print(i,flush=True)
    p.stdin.close();p.wait();print('FINI')
