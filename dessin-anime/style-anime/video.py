# image fixe -> plan animé (Wan 2.2 5B rapide, 3 passes) : python video.py MODELE TEXTES.pt IMAGES SORTIE L H [scene=duree_s …]
import torch,sys,time,os,numpy as np,subprocess
from PIL import Image
from diffusers import WanTransformer3DModel,AutoencoderKLWan
from scenes_ep1 import SC
M,T,I,O,W,H=sys.argv[1:7];W,H=int(W),int(H);A=dict(x.split('=') if '=' in x else (x,None) for x in sys.argv[7:]) or {k:None for k in SC};torch.set_num_threads(4);torch.set_grad_enabled(False)
E=torch.load(T);v=AutoencoderKLWan.from_pretrained(M+'/vae',torch_dtype=torch.bfloat16).eval();mu=torch.tensor(v.config.latents_mean).view(1,-1,1,1,1);sd=torch.tensor(v.config.latents_std).view(1,-1,1,1,1)
t=WanTransformer3DModel.from_pretrained(M+'/transformer',torch_dtype=torch.bfloat16).eval();print('charge',flush=True)
def sig(s,k=5.):s=s/1000;return s                                        # pas deja decales (1000,757,522)
for n,d in A.items():
    d=float(d or SC[n][1]);F=int(round(d*24/4))*4+1;a=time.time();im=Image.open(f'{I}/{n}.png').convert('RGB');s=max(W/im.width,H/im.height);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);x,y=(im.width-W)//2,(im.height-H)//3;im=im.crop((x,y,x+W,y+H))
    p=torch.from_numpy(np.asarray(im).copy()).permute(2,0,1)[None,:,None].float()/127.5-1;c=(v.encode(p.bfloat16()).latent_dist.mode().float()-mu)/sd
    g=torch.Generator().manual_seed(SC[n][2]);f=(F-1)//4+1;h,w=H//16,W//16;S=(1,48,f,h,w);x=torch.randn(S,generator=g);x[:,:,:1]=c;st=[1000,757,522]
    for j,q in enumerate(st):
        ts=torch.full((1,f*(h//2)*(w//2)),float(q));ts[:,:(h//2)*(w//2)]=0
        o=t(hidden_states=x.bfloat16(),timestep=ts,encoder_hidden_states=E[n].bfloat16(),return_dict=False)[0].float();x0=x-sig(q)*o
        x=x0 if j==2 else (1-sig(st[j+1]))*x0+sig(st[j+1])*torch.randn(S,generator=g);x[:,:,:1]=c;print(n,j,round(time.time()-a),flush=True)
    torch.save(x,f'{O}/{n}.pt');z=v.decode((x*sd+mu).bfloat16(),return_dict=False)[0][0].float();z=((z.clamp(-1,1)+1)*127.5).round().byte().permute(1,2,3,0).numpy()
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',f'{O}/{n}.mp4'],stdin=subprocess.PIPE);q.stdin.write(z.tobytes());q.stdin.close();q.wait();print(n,'ok',len(z),round(time.time()-a),flush=True)
