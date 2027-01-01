# Monte voix + bruitages + musique (tout est synthétisé) -> audio.wav et temps.js (repères et niveaux de bouche)
import numpy as np,subprocess,json
SR=44100;FPS=24;rng=np.random.default_rng(3)
def lit(k):
    a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f'v/{k}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).copy()
    h=SR//100;n=len(a)//h;e=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1));on=e>.008
    i=np.where(on)[0];out=[];sil=0;mx=30 if k!='m3' else 42
    for j in range(max(i[0]-3,0),min(i[-1]+8,n)):
        sil=0 if on[j] else sil+1
        if sil<=mx: out.append(a[j*h:(j+1)*h])
    x=np.concatenate(out);return x/np.abs(x).max()*.8
T=[l.rstrip('\n').split('|') for l in open('lignes.txt')];X={k:lit(k) for k,_,_ in T};Q={k:(q,t) for k,q,t in T};D={k:len(x)/SR for k,x in X.items()}
t=.55;L={};E={}
def dit(k,apres=.2):
    global t
    L[k]=t;t+=D[k]+apres
dit('n1',.15);E['crac']=t;t+=1.0;dit('n2',.25)
E['cuisine']=t;t+=.45;E['porte']=t;t+=.95;E['visage']=t-.25;dit('n3',.1);E['main']=t;t+=.75;E['clic']=t;t+=.55
dit('m1',.35);E['n4']=t-.1;dit('n4',.15);E['m2']=t-.05;dit('m2',.2);E['n5']=t-.1;dit('n5',.55);E['m3']=t-.15;dit('m3',.3)
E['prend']=t;t+=.55;E['cuillere']=t;t+=.45;dit('m4',.25);E['ouvre']=t;t+=.5;E['pot']=t-.1;dit('n6',.3);E['mot']=t-.15;dit('m5',.35)
E['cri']=t;L['x1']=t+.1;L['x2']=t+.55;t+=.55+D['x2']+.35;E['lit']=t;t+=.9;dit('p1',.35);E['cling']=t;t+=.45;E['iris']=t;t+=.75;E['fin']=t;t+=1.5
DUR=t;N=int(DUR*SR);V=np.zeros(N);S=np.zeros(N);M=np.zeros(N)
def add(B,x,t,g=1):
    i=int(t*SR);x=x[:max(0,N-i)];B[i:i+len(x)]+=x*g
n=lambda d:np.arange(int(d*SR))/SR
for k in L:add(V,X[k],L[k])
bruit=lambda d:rng.standard_normal(int(d*SR))
def filtre(x,a):
    y=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(y*np.exp(-(np.log(np.maximum(f,1)/a[0])/a[1])**2),len(x))
def pas():
    u=n(.09);return filtre(bruit(.09),(300,.6))*np.exp(-u*55)*3
def pizz(f,d=.35):
    u=n(d);return sum(np.sin(2*np.pi*f*h*u)*np.exp(-u*(9+5*h))/h for h in(1,2,3,4))
def glisse(f0,f1,d,w=0):
    u=n(d);f=f0*(f1/f0)**(u/d);p=2*np.pi*np.cumsum(f)/SR;return np.sin(p+w*np.sin(p*.5))
# bruitages
for i in range(7):
    if .2+i*.36<E['crac']:add(S,pas(),.2+i*.36,.45)
u=n(.85);f=95+60*np.sin(2*np.pi*1.3*u)+rng.standard_normal(len(u)).cumsum()*.03;ph=np.cumsum(f)/SR%1
add(S,filtre(np.where(ph<.12,1.,-.1)*(1+.5*np.sin(40*u)),(900,.8))*np.sin(np.pi*u/.85)**.5*1.6,E['crac'],.8)
add(S,filtre(bruit(.25),(500,.9))*np.exp(-n(.25)*18)*3,E['porte'],.6)
d=E['clic']-E['porte']-.05;u=n(d);ch=sum(np.sin(2*np.pi*f*u+.8*np.sin(2*np.pi*5*u+i))for i,f in enumerate((392,493.9,587.3,784,1174.7)))
add(S,ch*np.minimum(u/.5,1)*np.minimum((d-u)/.05,1),E['porte']+.05,.045)
for i in range(6):add(S,np.sin(2*np.pi*(1800+500*(i%3))*n(.3))*np.exp(-n(.3)*14),E['visage']+1.1+i*.22,.07)
add(S,filtre(bruit(.03),(2500,.7))*np.exp(-n(.03)*120)*6,E['clic'],.8)
def boum(g=1):
    u=n(.9);return (np.sin(2*np.pi*(48*u+14*(1-np.exp(-u*9))))*np.exp(-u*4.5)+filtre(bruit(.9),(180,.8))*np.exp(-u*12))*g
add(S,boum(),E['clic']+.5,.85)
# 3 coups sur « Pose. Ce. Yaourt. »
x=np.abs(X['m3']);h=SR//100;e=x[:len(x)//h*h].reshape(-1,h).max(1)>.06;mots=[];s=99
for i,b in enumerate(e):
    if b:
        if s>25:mots.append(i/100)
        s=0
    else:s+=1
E['mots']=[L['m3']+m for m in mots[:3]]
for m in E['mots']:add(S,boum(),m-.03,.7)
def vouf(d=.3):
    u=n(d);return filtre(bruit(d),(1200,.7))*np.sin(np.pi*u/d)**2*2
for k in('prend','cuillere','mot','lit'):add(S,vouf(),E[k],.35)
add(S,np.sin(2*np.pi*2600*n(.5))*np.exp(-n(.5)*9)+.6*np.sin(2*np.pi*3900*n(.5))*np.exp(-n(.5)*12),E['cuillere']+.22,.16)
add(S,glisse(300,1300,.07)*np.exp(-n(.07)*10),E['ouvre']+.15,.5)
add(S,glisse(520,130,.8,1.2)*np.minimum(1,(.8-n(.8))*8),E['pot']+.15,.16)
add(S,boum(),E['cri'],.8)
for i,f in enumerate((3100,2300,2900)):add(S,np.sin(2*np.pi*f*n(.35))*np.exp(-n(.35)*12),E['cling']+[0,.13,.21][i],.2/(i+1))
# musique : pizzicati « pas de loup », composition maison
def boucle(a,b,pas_,notes,g):
    i=0;t=a
    while t<b-.1:
        f=notes[i%len(notes)]
        if f:add(M,pizz(55*2**((f-9)/12)*2),t,g)
        t+=pas_;i+=1
boucle(.2,E['crac']-.05,.18,[9,0,16,0,15,0,16,0,9,0,18,0,17,0,16,0],.17)
boucle(E['cuisine'],E['porte'],.18,[9,0,16,0],.17)
boucle(E['n4'],E['m3']-.1,.21,[9,0,16,21,0,16,8,0,16,20,0,16],.12)
boucle(E['prend'],E['pot'],.21,[12,0,19,24,0,19,11,0,19,23,0,19],.12)
boucle(E['mot'],E['cri']-.3,.24,[9,0,0,8,0,0,7,0,0,6,0,0],.15)
for i,f in enumerate((21,25,28,33,0,33)):
    if f:add(M,pizz(55*2**((f-9)/12)*2,.6),E['fin']+i*.13,.22)
u=n(E['m3']+D['m3']-E['m3']);add(M,(np.sin(2*np.pi*55*u)+.5*np.sin(2*np.pi*58.3*u))*np.minimum(1,u*2),E['m3'],.16)
env=np.convolve(np.abs(V),np.ones(4000)/4000,'same');mix=V*.95+S*(1-.45*np.minimum(1,env*5))+M*(1-.5*np.minimum(1,env*5))
mix=np.tanh(mix*1.1);mix/=np.abs(mix).max()/.9
import wave
w=wave.open('brut.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((mix*32767).astype('<i2').tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i brut.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 44100 audio.wav',shell=True,check=True)
NF=int(DUR*FPS);B={}
for k in L:
    q=Q[k][0];b=B.setdefault(q,[0]*(NF+1));x=X[k]
    for f in range(NF+1):
        i=int((f/FPS-L[k])*SR)
        if 0<=i<len(x):b[f]=round(float(min(1,np.sqrt((x[i:i+SR//FPS]**2).mean())*4.2)),2)
json.dump({'fps':FPS,'dur':DUR,'nf':NF,'E':E,'B':B,'L':[{'k':k,'q':Q[k][0],'t':Q[k][1],'a':L[k],'b':L[k]+D[k]}for k in L]},open('temps.json','w'),ensure_ascii=False)
print(round(DUR,2),{k:(round(v,2) if not isinstance(v,list) else [round(z,2)for z in v])for k,v in E.items()});print({k:(round(L[k],2),round(D[k],2))for k in L})
