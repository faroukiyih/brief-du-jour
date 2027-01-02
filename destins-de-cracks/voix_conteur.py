"""python voix_conteur.py DOSSIER : lit DOSSIER/texte.txt avec la voix choisie (voix/conteur.wav), une ligne = un passage. Crée DOSSIER/voix.wav"""
import sys,os,torch,numpy as np,soundfile as sf
from pathlib import Path
from qwen_tts import Qwen3TTSModel
I=Path(__file__).parent;D=I/sys.argv[1]
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base',device_map='cpu',dtype=torch.bfloat16)
p=m.create_voice_clone_prompt(ref_audio=str(I/'voix/conteur.wav'),ref_text=(I/'voix/conteur.txt').read_text().strip())
o=[]
F=[int(x) for x in sys.argv[2:]]  # numéros des lignes à refaire, sinon tout
for i,l in enumerate((D/'texte.txt').read_text().strip().splitlines()):
    if F and i not in F:continue
    torch.manual_seed(5+i);w,sr=m.generate_voice_clone(text=l,language='French',voice_clone_prompt=p,max_new_tokens=400)
    sf.write(D/f'p{i}.wav',w[0],sr);o+=[w[0],np.zeros(int(sr*.25),np.float32)];print(i,round(len(w[0])/sr,1),flush=True)
if not F:sf.write(D/'voix.wav',np.concatenate(o),sr);print('fini')
