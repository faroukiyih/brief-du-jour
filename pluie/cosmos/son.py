# nappe accordée à 432 Hz, boucle parfaite de 16 min ; repères 432, 528, 741 et 963 Hz en fond
import numpy as np,scipy.fft as sf,soundfile as so,sys
SR=44100;T=960;n=SR*T;t=np.arange(n,dtype=np.float64)/SR;rs=np.random.RandomState(7);out=np.zeros((2,n),np.float32);cyc=lambda f:round(f*T)/T
def nt(m):return 432*2**((m-69)/12)
AC=[[45,52,57,60,64,71],[41,53,57,60,64,67],[48,52,55,60,64,74],[43,50,55,59,62,69]]  # la m9, fa maj7, do 9, sol 9
D=24.;K=int(T/D)
for c in range(K):
    a=AC[c%4];x0=c*D;d=((t-x0+T/2)%T)-T/2;ix=np.nonzero(abs(d-D/2)<D)[0];u=(d[ix]-D/2)/D;e=np.cos(u*np.pi/2)**2
    for j,m in enumerate(a):
        for s in range(2):
            f=nt(m);z=np.zeros(len(ix))
            for de in (-.10,.0,.13):
                F=cyc(f+de*(1+rs.rand()));ph=rs.rand()*6.28;w=2*np.pi*F*t[ix]+ph;z+=np.sin(w)+.28*np.sin(2*w+1)*(m<62)+.10*np.sin(3*w)*(m<56)
            am=(.9 if j==0 else .5 if j<3 else .30)*(.75+.25*np.sin(2*np.pi*(t[ix]/(11+j*2.3))+s*1.3+j));out[s,ix]+=(z*e*am*.05).astype(np.float32)
for i,f in enumerate((432,528,741,963)):   # une fréquence à la fois, très douce
    g=np.clip(np.sin(2*np.pi*(t/240-i/4)),0,1)**2
    for s in range(2):out[s]+=(np.sin(2*np.pi*(f+(s*2-1)*0)*t)*g*(.014 if f<600 else .006)).astype(np.float32)
P=[69,72,76,79,81,84]
x=6.
while x<T-3:
    m=P[rs.randint(6)];f=nt(m);l=np.arange(int(SR*5))/SR;b=(np.sin(2*np.pi*f*l)+.25*np.sin(4.0*np.pi*f*l)*np.exp(-l*3))*np.exp(-l*1.1)*np.clip(l/.03,0,1)*np.clip((5-l)/.5,0,1)*.045*(.5+.5*rs.rand());i=(int(x*SR)+np.arange(len(l)))%n;p=rs.rand()*.6+.2;out[0,i]+=(b*p).astype(np.float32);out[1,i]+=(b*(1-p)).astype(np.float32);x+=rs.choice([4,6,8,12])+rs.rand()*.4
r=np.arange(SR*7)/SR
for s in range(2):
    ir=np.zeros(n,np.float32);h=rs.randn(len(r))*np.exp(-r*.95)*np.clip(r/.06,0,1);H_=sf.rfft(h);fr=np.fft.rfftfreq(len(h),1/SR);h=sf.irfft(H_/(1+(fr/1800)**2),len(h));h/=np.sqrt((h**2).sum());ir[:len(h)]=h*1.5;ir[0]=.45
    w=sf.rfft(rs.randn(n).astype(np.float32));fq=sf.rfftfreq(n,1/SR);w*=1/np.maximum(fq,90)**.9*(fq>60)/(1+(fq/900)**4);v=sf.irfft(w,n);v/=v.std()
    out[s]=sf.irfft(sf.rfft(out[s])*sf.rfft(ir),n)+v*(.006+.006*(.5-.5*np.cos(2*np.pi*t/12)))
out/=abs(out).max()/.7;so.write('son.wav',out.T,SR,subtype='PCM_16');print('FINI',abs(out).max())
