# repères des mots, par ligne -> minutage.json
import glob,json,re,difflib,unicodedata,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
m=WhisperModel(glob.glob('/tmp/claude-0/s/685965535136/scratchpad/hf/hub/models--Systran--faster-whisper-small/snapshots/*')[0],device='cpu',compute_type='int8',cpu_threads=4)
n=lambda s:re.sub(r'\W','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
O=[];V=[];t=0
for d in 'ab':
    for i,l in enumerate(open(d+'/texte.txt').read().strip().splitlines()):
        w,sr=sf.read(f'{d}/p{i}.wav',dtype='float32');a=np.interp(np.arange(0,len(w),sr/16000),np.arange(len(w)),w).astype(np.float32)
        s,_=m.transcribe(a,language='fr',word_timestamps=True,beam_size=5,initial_prompt='Jamie Vardy, Leicester, Stocksbridge, Halifax, Fleetwood, Sheffield Wednesday, Burnley')
        W=[(x.start,x.end,n(x.word)) for y in s for x in y.words];T=l.split();N=[n(x) for x in T];P=[None]*len(T)
        for g in difflib.SequenceMatcher(None,N,[x[2] for x in W],False).get_matching_blocks():
            for k in range(g.size):
                if N[g.a+k]:P[g.a+k]=W[g.b+k][0]
        D=len(w)/sr;k=[(j,p) for j,p in enumerate(P) if p is not None];k=[(-1,0)]+k+[(len(T),D)]
        P=np.interp(range(len(T)),[x[0] for x in k],[x[1] for x in k]);O.append(dict(t=round(t,3),d=round(D,3),mots=[(x,round(float(t+p),2)) for x,p in zip(T,P)]));print(len(O)-1,round(t,2),round(D,1),round(len(W)/len(T),2),' '.join(x[2] for x in W)[:400],flush=True)
        V+=[w,np.zeros(int(sr*.45),np.float32)];t+=D+int(sr*.45)/sr
sf.write('voix.wav',np.concatenate(V),sr);json.dump(O,open('minutage.json','w'),ensure_ascii=False);print('total',t)
