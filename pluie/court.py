from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda n,s:ImageFont.truetype(f'/home/user/brief-du-jour/fonts/{n}.ttf',s)
def t(lines,out,y):
    o=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(o)
    for s,f,z,c in lines:d.text((540,y),s,font=F(f,z),fill=c,anchor='mm');y+=int(z*1.12)
    om=Image.new('RGBA',o.size,(0,0,0,0));om.putalpha(o.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v:min(255,int(v*1.5))));om.alpha_composite(o);om.save(out)
t([("Tu n'arrives pas à dormir ?",'bold',74,(255,255,255,255)),("Écoute la pluie sur la tôle",'semi',56,(255,214,150,255))],'t1.png',330)
t([("10 heures complètes",'bold',70,(255,255,255,255)),("sur It's Time To Sleep",'semi',56,(255,214,150,255))],'t2.png',330)
Image.open('n-1920.png').convert('RGB')
