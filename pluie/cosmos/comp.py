import numpy as np,sys
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter as G,zoom
n=sys.argv[1];W,H=map(int,sys.argv[2:4]);L=lambda k:np.asarray(Image.open(f'{n}-{k}.png').convert('RGBA')).astype(np.float32)/255
rs=np.random.RandomState(11)
def fbm(w,h,o=7,sx=1):
    a=np.zeros((h,w),np.float32);k=1
    for i in range(o):
        q=zoom(rs.randn(int(3*2**i)+2,int(3*2**i*w/h*sx)+2),1,order=1);q=np.asarray(Image.fromarray(q.astype(np.float32)).resize((w,h),Image.BICUBIC));a+=q*k;k*=.55
    a-=a.min();return a/a.max()
def nebuleuse(w,h):
    a,b,c=fbm(w,h),fbm(w,h),fbm(w,h);yy,xx=np.mgrid[0:h,0:w];u=(xx/w-.45);v=(yy/h-.30);d=v+.35*u+.10*(a-.5);band=np.exp(-(d/.20)**2)
    d1=np.clip(band*(b*1.6-.35),0,1);d2=np.clip(band*(c*1.9-.7),0,1);fil=np.exp(-(abs(a-.5)/.035))*band*.35
    img=np.zeros((h,w,3),np.float32)+np.array([.008,.012,.055]);img+=d1[...,None]*np.array([.06,.28,.62])+d2[...,None]*np.array([.52,.12,.55])+(d1*d2*1.5)[...,None]*np.array([1,.65,.5])+fil[...,None]*np.array([.2,.5,.7])
    img*=(1-.75*np.clip(np.exp(-(abs(b-.47)/.03))*band,0,1))[...,None]
    for k,(q,sz) in enumerate(((.0035,.5),(.0007,1.1),(.00012,2.2))):
        s=np.zeros((h,w),np.float32);m=rs.rand(h,w)<q*(960/w)*(.5+1.5*band);s[m]=rs.rand(m.sum())**2+.15;s=G(s,sz*w/1400)*(6+22*k*sz);col=np.array([.75,.87,1]);img+=s[...,None]*col
    return img
if __name__=='__main__':
    bg=nebuleuse(W,H);dr,ce,co=L('drap'),L('cerveau'),L('corps');o=bg
    o=o*(1-dr[...,3:])+dr[...,:3]**1.35*dr[...,3:]*.55
    cb=ce[...,:3]**2.1*np.array([1,.55,.85])*ce[...,3:];cg=co[...,:3]**1.9*np.array([.55,.85,1.1])*co[...,3:]*.62
    o=o*(1-.35*co[...,3:]);gl=lambda x,s:np.stack([G(x[...,i],s*W/1920) for i in range(3)],-1)
    o=o*(1-.9*ce[...,3:])+cb*.95+cg*(1-.55*ce[...,3:])+gl(cb,10)*.35+gl(cb,60)*.8+gl(cg,5)*.35+gl(cg,40)*.35
    Image.fromarray((np.clip(1-np.exp(-o*1.25),0,1)*255).astype(np.uint8)).save('e.png')
