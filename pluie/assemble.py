import json,subprocess
t=json.load(open('pluie.wav.json'));d={s:p for s,p in t};L=[]
for k in range(60):L.append('c' if k not in d else ('f1' if d[k]>.48 else 'f2' if k%2==0 else 'f3'))
open('liste.txt','w').write(''.join(f"file 'seg/L-{x}.mp4'\n" for _ in range(30) for x in L));print(len(L)*30*20/3600,'h',L.count('c'))
