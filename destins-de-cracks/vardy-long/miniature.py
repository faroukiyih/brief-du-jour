import sys;sys.argv=['x','/tmp'];import montage_long as m
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
W,H=1280,720;im=Image.new('RGB',(W,H));g=m.vue(m.img('steels07'),640,720,.7045,.25,4.1);b=g.filter(ImageFilter.GaussianBlur(22));b=ImageEnhance.Brightness(b).enhance(.5);e=Image.new('L',(640,720),0);ImageDraw.Draw(e).ellipse((185,110,455,480),fill=255);ImageDraw.Draw(e).polygon([(150,720),(165,520),(250,430),(390,430),(490,520),(510,720)],fill=255);b.paste(g,(0,0),e.filter(ImageFilter.GaussianBlur(14)));g=b;g=ImageEnhance.Color(g).enhance(.25);d=m.vue(m.img('2015'),700,720,.49,.2,1.75);d=ImageEnhance.Contrast(ImageEnhance.Color(d).enhance(1.25)).enhance(1.12)
im.paste(d,(580,0));k=Image.new('L',(W,H),0);ImageDraw.Draw(k).polygon([(0,0),(680,0),(570,720),(0,720)],fill=255);f=Image.new('RGB',(W,H));f.paste(g,(0,0));f.paste(g.crop((600,0,640,720)),(640,0));im.paste(f,(0,0),k)
D=ImageDraw.Draw(im);D.line([(680,0),(570,720)],fill=m.OR,width=12)
v=Image.new('L',(1,H));[v.putpixel((0,y),int(230*max(0,(y-400)/320)**.8)) for y in range(H)];im.paste((0,0,0),(0,0),v.resize((W,H)))
t=lambda x,y,s,z,c,a='mm':D.text((x,y),s,font=m.fo('titre.ttf',z),fill=c,anchor=a,stroke_width=8,stroke_fill=(0,0,0))
t(300,610,'CONDAMNÉ',170,m.RO);t(940,610,'CHAMPION',190,m.OR);t(120,70,'2007',100,m.BL);
im.save('miniature.jpg',quality=92)
