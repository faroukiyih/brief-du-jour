src=open('id.py').read().split('S=1600;')[0];exec(src)
for k in('duo','roi'):
    B=fond(2560,1440,.5,.5).convert('RGBA');d=ImageDraw.Draw(B);r=Image.open(f'r-{k}.png').convert('RGBA');z=400;r=r.resize((z,z),Image.LANCZOS)
    B.alpha_composite(r,(515,720-z//2));x=930
    d.text((x,676),'DESTINS',font=F('titre',178),fill=(255,255,255),anchor='lm');w=d.textlength('DESTINS ',font=F('titre',178));d.text((x+w,676),'DE CRACKS',font=F('titre',178),fill=OR,anchor='lm')
    d.text((x+6,800),'Les histoires les plus folles du foot',font=F('semi',54),fill=(220,230,225),anchor='lm');print(x+w+d.textlength('DE CRACKS',font=F('titre',178)))
    B.convert('RGB').save(f'banniere-{k}.png')
o=Image.new('RGB',(1550,1090),(40,40,40));o.paste(Image.open('vue3.png'),(0,0));o.paste(Image.open('banniere-duo.png').resize((760,428)),(5,650));o.paste(Image.open('banniere-roi.png').resize((760,428)),(785,650));o.save('vue4.png')
