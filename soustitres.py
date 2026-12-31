"""python3 soustitres.py DOSSIER MAX : voix.srt -> sous-titres.srt. Coupe les blocs de plus de MAX caracteres, applique DOSSIER/nombres.txt (lettres=chiffres)."""
import re,sys
from pathlib import Path
D=Path(sys.argv[1]);M=int(sys.argv[2]);R=[l.split('=') for l in (D/'nombres.txt').read_text().splitlines() if '=' in l]
S=lambda t:sum(int(a)*b for a,b in zip(re.split('[:,]',t),(3600,60,1,.001)))
def T(x):m=round(x*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'
o=[]
for b in (D/'voix.srt').read_text().strip().split('\n\n'):
    l=b.splitlines();a,z=[S(x.strip()) for x in l[1].split('-->')];t=' '.join(l[2:])
    for x,y in R:t=t.replace(x,y)
    t=re.sub(r' ([:?!%»])','\u00a0\\1',t);n=-(-len(t)//M);c=[t]
    while max(map(len,c))>M:
        i=max(range(len(c)),key=lambda k:len(c[k]));s=c[i];h=len(s)/2
        p=min((m.start() for m in re.finditer(' ',s)),key=lambda k:abs(k-h)-(16 if s[k-1] in ',:' else 0));c[i:i+1]=[s[:p],s[p+1:]]
    L=sum(map(len,c))
    for s in c:e=a+(z-a)*len(s)/L;o.append((a,e,s));a,z,L=e,z,L-len(s)
(D/'sous-titres.srt').write_text('\n\n'.join(f'{i}\n{T(a)} --> {T(z)}\n{s}' for i,(a,z,s) in enumerate(o,1))+'\n')
