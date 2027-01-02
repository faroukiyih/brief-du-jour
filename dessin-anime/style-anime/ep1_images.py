# images de l'épisode 1 (vertical) : python ep1_images.py SORTIE [noms…]
import torch,sys,time,os
from diffusers import StableDiffusionXLPipeline,EulerAncestralDiscreteScheduler
D='/tmp/claude-0/s/685965535136/scratchpad/anime/';O=sys.argv[1]+'/';F=sys.argv[2:];torch.set_num_threads(4)
p=StableDiffusionXLPipeline.from_pretrained(D+'m',torch_dtype=torch.bfloat16)
p.scheduler=EulerAncestralDiscreteScheduler.from_config(p.scheduler.config);p.vae.to(torch.float32);p.vae.enable_tiling()
Q=', anime screencap, movie, cinematic lighting, detailed background, masterpiece, high score, great score, absurdres'
NG='lowres, bad anatomy, bad hands, text, error, missing finger, extra digits, fewer digits, cropped, worst quality, low quality, low score, bad score, average score, signature, watermark, username, blurry, nsfw'
N='1boy, male child, solo, short messy black hair, brown eyes, red t-shirt, blue shorts, '
M='1girl, mature female, mother, solo, black hair, hair bun, yellow bathrobe, closed clothes, '
P='1boy, adult male, father, solo, short brown hair, mustache, blue striped pajamas, '
L={'couloir':(N+'full body, tiptoeing, walking, barefoot, dark hallway, wooden floor, night, moonlight from window, blue tones, sneaking, smirk',31),
'pieds':(N+'upper body, frozen, annoyed, finger to own lips, shushing, looking down, sweatdrop, dark hallway, night, moonlight, blue tones',52),
'lumiere':(N+'upper body, facing viewer, opening door, warm golden light on face, amazed, sparkling eyes, open mouth smile, dark kitchen, night',33),
'yaourt':('no humans, one white yogurt cup, alone, centered, empty refrigerator, simple background, golden light rays, sparkle, glowing, food focus, still life',54),
'porte':(M+'full body, silhouette, long bathrobe, standing in doorway, crossed arms, backlighting, long shadow, dark kitchen, night, glowing eyes, from afar',55),
'surpris':(N+'upper body, scared, screaming, open mouth, wide-eyed, sweat, holding white cup, in front of open refrigerator, night, bright light',36),
'mere1':(M+'portrait, close-up, raised eyebrow, suspicious, half-closed eyes, looking down, closed mouth, warm kitchen light, night, from below',37),
'innocent':(N+'upper body, holding small white yogurt cup, hugging cup to chest, forced smile, sweatdrop, looking up, kitchen, warm light, night',58),
'yeux':(M+'extreme close-up, eye focus, glaring, angry, shaded face, orange rim light, dark background, intense',39),
'contente':(M+'upper body, happy, smile, closed eyes, holding small white yogurt cup, holding spoon, blush, standing, kitchen, warm golden light, night',60),
'vide':(M+'upper body, looking down at white cup in hands, shocked, wide-eyed, open mouth, kitchen, warm light, night',41),
'mot':('no humans, still life, blank yellow sticky note on white cup, wooden table, spoon, warm lamp light, night, close-up, paper',42),
'cri_n':(N+'portrait, close-up, screaming, angry, open mouth, teeth, looking to the side, dramatic orange light, dark background, night',63),
'cri_m':(M+'portrait, close-up, screaming, angry, open mouth, teeth, looking to the side, dramatic orange light, dark background, night',64),
'papa':(P+'in bed, lying, under blanket, awake, wide-eyed, sweatdrop, spoon in mouth, white cream on mustache, guilty, bedroom, night, warm lamp light',44)}
for k,(t,s) in L.items():
    if (F and k not in F) or (not F and os.path.exists(O+k+'.png')):continue
    a=time.time();l=p(prompt=t+Q,negative_prompt=NG,num_inference_steps=26,guidance_scale=5,width=832,height=1216,generator=torch.Generator().manual_seed(s),output_type='latent').images
    with torch.no_grad():x=p.vae.decode(l.float()/p.vae.config.scaling_factor).sample
    p.image_processor.postprocess(x)[0].save(O+k+'.png');print(k,round(time.time()-a),flush=True)
