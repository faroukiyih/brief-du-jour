# scène photo réaliste (RealVisXL V5.0, openrail++) : python image.py DOSSIER_MODELE SORTIE L H GRAINES(1,2) [fichier]
import torch,sys,time
from diffusers import StableDiffusionXLPipeline,DPMSolverMultistepScheduler
M,O,W,H,G=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),[int(x) for x in sys.argv[5].split(',')];torch.set_num_threads(4)
p=StableDiffusionXLPipeline.from_pretrained(M,torch_dtype=torch.bfloat16,variant='fp16')
p.scheduler=DPMSolverMultistepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True,algorithm_type='sde-dpmsolver++');p.vae.to(torch.float32);p.vae.enable_tiling()
T=['photo inside a parked car at night, adult woman sleeping peacefully in reclined passenger seat, wrapped in thick knitted blanket, eyes closed, large side window covered with raindrops, heavy rain outside, blurry street lights, dark blue night, warm dim dashboard light, cozy, cinematic, film grain, ultra detailed',
'photo from the back of a van at night, adult person sleeping under a thick duvet on a mattress, large rear window covered with raindrops, heavy rain and dark forest outside, blue moonlight, small warm lantern, cozy camper, cinematic, ultra detailed']
N='cartoon, painting, illustration, 3d render, text, watermark, logo, bad hands, extra fingers, deformed, bright daylight, open eyes, nsfw, low quality, blurry face'
for i,t in enumerate(T):
    for g in G:
        a=time.time();l=p(prompt=t,negative_prompt=N,num_inference_steps=24,guidance_scale=5,width=W,height=H,generator=torch.Generator().manual_seed(g),output_type='latent').images
        with torch.no_grad():x=p.vae.decode(l.float()/p.vae.config.scaling_factor).sample
        p.image_processor.postprocess(x)[0].save(f'{O}/v{i}-{g}.png');print(i,g,round(time.time()-a),flush=True)
