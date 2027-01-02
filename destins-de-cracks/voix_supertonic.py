from supertonic import TTS
import inspect
t=TTS(auto_download=True);print(inspect.signature(t.synthesize))
x=open('texte2.txt').read().strip()
for v in ['M2','M4']:
    w,d=t.synthesize(x,voice_style=t.get_voice_style(voice_name=v),lang='fr',speed=1.1,total_steps=12);t.save_audio(w,f'vx/st2-{v}.wav');print(v,d)
