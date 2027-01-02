# textes -> vecteurs (une fois) : python textes_video.py MODELE SORTIE.pt
import torch,sys;from transformers import AutoTokenizer,UMT5EncoderModel;from scenes_ep1 import SC,ST
M,O=sys.argv[1:3];torch.set_num_threads(4);k=AutoTokenizer.from_pretrained(M+'/tokenizer');e=UMT5EncoderModel.from_pretrained(M+'/text_encoder',dtype=torch.bfloat16).eval();R={}
with torch.no_grad():
    for n,v in SC.items():
        i=k(v[0]+ST,return_tensors='pt',truncation=True,max_length=512);h=e(**i).last_hidden_state[0].float();R[n]=torch.cat([h,h.new_zeros(512-len(h),h.shape[1])])[None].half();print(n,len(h),float(h.std()),flush=True)
torch.save(R,O)
