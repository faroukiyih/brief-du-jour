# voix + nappe et coups synthétisés (aucune musique extérieure) -> audio.wav
import json,sys,subprocess,numpy as np,soundfile as so
M=json.load(open('minutage.json'));SR=48000;FIN=M[-1]['t']+M[-1]['d']+3.5;n=int(FIN*SR)
v=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voix.wav','-af','loudnorm=I=-15:TP=-2','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32);v=np.pad(v,(0,max(0,n-len(v))))[:n]
rs=np.random.RandomState(2);m=np.zeros(n)
def q(l,w,k=0):return [x for x in M[l]['mots'] if x[0].lower().startswith(w.lower())][k][1]
def add(x,a,g):
    i=max(0,int(a*SR));k=min(len(x),n-i);m[i:i+k]+=x[:k]*g
def nappe(a,b,N,g):
    u=np.arange(int((b-a)*SR))/SR;e=np.clip(u/1.5,0,1)*np.clip((b-a-u)/1.5,0,1);add(sum(np.sin(2*np.pi*f*(1+d)*u+rs.rand()*6)/k**.8 for k,f in enumerate(N,1) for d in(-.002,.0015))*e*(1+.15*np.sin(2*np.pi*.13*u)),a,g)
Am=(55,110,130.8,164.8,220);F=(43.65,87.3,130.8,174.6,220);Dm=(36.7,73.4,110,146.8,174.6);C=(65.4,130.8,164.8,196,261.6,329.6);G=(49,98,146.8,196,246.9,293.7)
A=[Am,F,Am,F,Dm,Am,C,G,Dm,F,Am,C,G,C,F,G,C]
for i,l in enumerate(M):
    b=M[i+1]['t'] if i+1<len(M) else FIN
    nappe(max(0,l['t']-1),min(b+.7,FIN),A[i],.018 if i in(4,5,8,10) else .021)
def coup(a,g):
    u=np.arange(int(.9*SR))/SR;add(np.sin(2*np.pi*(38*u+26*(1-np.exp(-u*14))/14*3))*np.exp(-u*5)+np.convolve(rs.randn(len(u)),np.ones(12)/12,'same')*np.exp(-u*28)*.5,a,g)
for l in M:coup(max(0,l['t']-.1),.2)
for l,w,g in((0,'Ils',.45),(0,'bracelet',.35),(2,'Trop',.35),(4,'condamne',.4),(7,'million',.35),(8,'Cinq',.35),(11,'Huit',.3),(11,'neuf',.35),(11,'dix',.4),(12,'But',.55),(12,'Onze',.5),(13,"c'est",.5),(15,'deux',.3)):coup(q(l,w),g)
def pouls(a,b,p,g):
    u=np.arange(int(.09*SR))/SR
    for x in np.arange(a,b,p):add(np.sin(2*np.pi*58*u)*np.exp(-u*45),x,g)
pouls(M[5]['t'],M[6]['t'],.6,.13);pouls(M[11]['t'],q(12,'But'),.5,.14);pouls(M[13]['t'],M[14]['t'],.5,.12)
def foule(a,d,g): # rumeur de stade synthétique
    u=np.arange(int(d*SR))/SR;y=np.fft.rfft(rs.randn(len(u)));f=np.fft.rfftfreq(len(u),1/SR);x=np.fft.irfft(y*np.exp(-(np.log(np.maximum(f,1)/750)/.75)**2),len(u));add(x/x.std()*np.clip(u/.35,0,1)*np.exp(-np.clip(u-1.2,0,9)*.8),a,g)
foule(q(0,'Ils')-.3,5,.03);foule(q(12,'But')-.05,6,.05);foule(q(13,"c'est")-.1,5,.04)
env=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'));m*=1-.35*np.clip(env/.08,0,1);x=np.tanh((v+m)*1.05)*.93;x[-SR:]*=np.linspace(1,0,SR);so.write(sys.argv[1]+'/audio.wav',x,SR);print(FIN)
