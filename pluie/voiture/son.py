"""Grosse pluie entendue depuis une voiture : vraie pluie + toit, pare-brise, capot. son.py DUREE_S SORTIE.wav GRAINE  -> boucle sans raccord"""
import numpy as np,sys,json
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
D,OUT,SEED=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]);SR=44100;X=6;N=(D+X)*SR;R=np.random.default_rng(SEED)
bp=lambda a,b,o=2:butter(o,[a,b],'band',fs=SR,output='sos');lp=lambda f,o=2:butter(o,f,fs=SR,output='sos');hp=lambda f,o=2:butter(o,f,'high',fs=SR,output='sos')
F=lambda s,x:sosfilt(s,x).astype(np.float32)
def norm(x):return x/np.sqrt(np.mean(x**2)+1e-12)
def env(per,lo,hi):
    k=int((D+X)/per)+4;p=R.uniform(lo,hi,k);t=np.arange(N)/SR/per;i=t.astype(int);u=t-i;u=(1-np.cos(np.pi*u))/2;return (p[i]*(1-u)+p[i+1]*u).astype(np.float32)
def gouttes(rate,fl,fh,dec,sig):
    """impacts resonants de la tole : modes amortis, volumes log-normaux"""
    y=np.zeros(N,np.float32);nk=28
    for _ in range(nk):
        f=np.exp(R.uniform(np.log(fl),np.log(fh)));tau=dec*R.uniform(.6,1.5);n=int(tau*6*SR);t=np.arange(n)/SR
        k=np.zeros(n)
        for r,a in((1,1),(R.uniform(1.4,1.7),.6),(R.uniform(2.1,2.7),.4),(R.uniform(3.2,4.1),.22)):k+=a*np.sin(2*np.pi*f*r*t+R.uniform(0,6))*np.exp(-t/tau*(r**.7))
        k*=1-np.exp(-t*2500);c=R.poisson(rate*(D+X)/nk);tr=np.zeros(N,np.float32);np.add.at(tr,R.integers(0,N-n,c),(R.lognormal(0,sig,c)*R.choice([-1,1],c)).astype(np.float32))
        y+=fftconvolve(tr,k.astype(np.float32))[:N].astype(np.float32)
    return norm(y)
_,P=wavfile.read('reel/pluie.wav');P=sosfilt(hp(95,4),P[int(4*SR):]/32768.)
_e=np.sqrt(np.convolve(P**2,np.ones(SR)/SR,'same'));P=(P/np.maximum(_e,_e.mean()*.3)).astype(np.float32);P=np.clip(P,-5,5)
def vraie():
    '''vraie pluie : longs grains fondus, tires au hasard, jamais deux fois le meme enchainement'''
    y=np.zeros(N,np.float32);g=int(5*SR);w=np.sin(np.pi*(np.arange(g)+.5)/g).astype(np.float32);h=g//2
    for i in range(-h,N,h):
        o=int(R.integers(0,len(P)-g));a=max(0,i);b=min(N,i+g)
        if b>a:y[a:b]+=(P[o:o+g]*w)[a-i:b-i]
    return norm(y)
def canal(ch):
    w=lambda:R.standard_normal(N).astype(np.float32)
    fond=norm(F(bp(220,5600,1),w()))*env(11,.8,1.12)                 # rideau de pluie
    foret=norm(F(bp(900,9000,1),w()))*env(17,.7,1.2)                 # pluie sur les arbres
    tole=gouttes(2200,260,1100,.007,.75)*env(9,.7,1.25)              # toit de la voiture, mat
    gros=gouttes(110,120,420,.016,.9)*env(7,.55,1.3)                  # grosses gouttes, caisse de resonance
    egout=gouttes(300,1500,4200,.0025,.8)*env(13,.5,1.3)             # pare-brise et vitres
    b=np.cumsum(w());b=F(hp(42),b.astype(np.float32));grave=norm(F(lp(140),b))*env(23,.75,1.15)
    return vraie()*.58*env(29,.85,1.12)+vraie()*.36*env(19,.65,1.25)+fond*.15+foret*.03+tole*.30+gros*.24+egout*.09+grave*.24
s=np.stack([canal(0),canal(1)],1);m=s.mean(1,keepdims=True);s=m*.35+s*.8
s=np.stack([F(lp(5200,1),s[:,i]) for i in(0,1)],1)
# boucle : fondu a puissance constante fin -> debut
x=X*SR;u=np.linspace(0,np.pi/2,x)[:,None];t=s[D*SR:].copy();s=s[:D*SR];s[:x]=s[:x]*np.sin(u)+t*np.cos(u)
s=s/np.sqrt(np.mean(s**2))
# tonnerre lointain
G=20;seg=2;ton=[];t=seg*G+5+2.6
while t<D-38:
    n=int(R.uniform(9,17)*SR);tt=np.arange(n)/SR;k=int(R.integers(3,8));e=np.zeros(n);pr=float(R.uniform(.35,.95))
    for j in range(k):
        a=0 if j==0 else R.uniform(.2,6.5);at=R.uniform(.05,.5);g=np.clip(tt-a,0,None);e+=R.uniform(.35,1)*(1-np.exp(-g/at))*np.exp(-g/R.uniform(.9,2.9))
    e/=e.max();e*=np.clip((n/SR-tt)/2.5,0,1);c=np.zeros((n,2))
    base=np.cumsum(R.standard_normal(n));base-=base.mean()
    for i in(0,1):
        l=norm(sosfilt(bp(28,95+70*pr),base+.4*np.cumsum(R.standard_normal(n))));h=norm(sosfilt(bp(90,420),R.standard_normal(n)));gr=np.interp(tt,np.arange(0,n/SR+1,.09),R.uniform(.35,1.3,len(np.arange(0,n/SR+1,.09))))
        c[:,i]=(l*1.0+h*.22*pr)*e*gr
    i=int(t*SR);s[i:i+n]+=c*(.5+.8*pr);ton.append([seg,round(pr,2)]);seg+=int(R.integers(3,7));t=seg*G+5+(3.6-2.6*float(R.random()))
s=s/np.sqrt(np.mean(s**2))*.12;s=np.tanh(s*1.1)/1.1
wavfile.write(OUT,SR,(np.clip(s,-1,1)*32767).astype(np.int16));json.dump(ton,open(OUT+'.json','w'));print(OUT,len(ton),'tonnerres')
