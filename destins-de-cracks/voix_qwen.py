import torch,time,soundfile as sf,sys
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.bfloat16)
x=open('texte2.txt').read().strip();print('charge',flush=True)
D={'pote2':"Native French man from Paris, 30 years old, low-mid masculine voice, no foreign accent. Natural, warm, conversational, telling an incredible true story to a friend late at night, spontaneous rhythm, short suspense pauses, sincere amazement. Close microphone, not an announcer.",
'passion2':"Native French man, 30 years old, deep masculine chest voice, no foreign accent. Passionate football storyteller on YouTube, punchy and energetic but natural, builds suspense then bursts with amazement on key facts, strong intonation."}
for i,(k,d) in enumerate(D.items()):
    a=time.time();torch.manual_seed(21+i)
    w,sr=m.generate_voice_design(text=x,language='French',instruct=d,max_new_tokens=600)
    sf.write(f'vx/qw-{k}.wav',w[0],sr);print(k,round(len(w[0])/sr,1),round(time.time()-a),flush=True)
