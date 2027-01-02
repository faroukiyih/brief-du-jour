import torch,sys,time
from diffusers import StableDiffusionXLPipeline,EulerAncestralDiscreteScheduler
D='/tmp/claude-0/s/685965535136/scratchpad/anime/';torch.set_num_threads(4)
p=StableDiffusionXLPipeline.from_pretrained(D+'m',torch_dtype=torch.bfloat16)
p.scheduler=EulerAncestralDiscreteScheduler.from_config(p.scheduler.config);p.vae.to(torch.float32);p.vae.enable_tiling()
Q=', anime screencap, movie, cinematic lighting, warm golden light, detailed background, masterpiece, high score, great score, absurdres'
NG='lowres, bad anatomy, bad hands, text, error, missing finger, extra digits, fewer digits, cropped, worst quality, low quality, low score, bad score, average score, signature, watermark, username, blurry, nsfw'
N='1boy, male child, solo, short messy black hair, brown eyes, red t-shirt, blue shorts, '
L={'visage':N+'upper body, covering own mouth, nervous, sweatdrop, wide-eyed, looking to the side, sunset, his shadow on yellow wall',
'frigo':N+'from side, full body, standing, open refrigerator, glowing light, dark kitchen, night, holding yogurt, spoon, guilty',
'mere':'1girl, mature female, mother, black hair, hair bun, yellow apron, hands on own hips, angry, glaring, standing in doorway, backlighting, sunset, indoors, long shadow, from below'}
for i,(k,t) in enumerate(L.items()):
    a=time.time();l=p(prompt=t+Q,negative_prompt=NG,num_inference_steps=26,guidance_scale=5,width=1216,height=832,generator=torch.Generator().manual_seed(21+i),output_type='latent').images
    with torch.no_grad():x=p.vae.decode(l.float()/p.vae.config.scaling_factor).sample
    p.image_processor.postprocess(x)[0].save(D+k+'.png');print(k,round(time.time()-a),flush=True)
