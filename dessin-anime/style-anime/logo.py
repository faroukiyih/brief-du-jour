from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
A='/tmp/claude-0/s/685965535136/scratchpad/anime/';F=lambda z:ImageFont.truetype('../fonts/titre.ttf',z)
a=Image.open(A+'visage.png').convert('RGB');a=a.resize((a.width*4,a.height*4),Image.LANCZOS).filter(ImageFilter.UnsharpMask(4,80,2));a=ImageEnhance.Color(a).enhance(1.12)
# logo : visage plein cadre
l=a.crop((485*4,120*4,845*4,480*4)).resize((1024,1024),Image.LANCZOS);l.save('style-anime/logo.png')
# bannière 2560x1440, zone visible partout : 1546x423 au centre
W,H=2560,1440;b=Image.new('RGB',(W,H));s=1.75;q=a.resize((int(1216*s),int(832*s)),Image.LANCZOS);X,Y=1745-int(655*s),735-int(310*s)
fond=a.crop((300*4,40*4,520*4,120*4)).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(120));b.paste(fond)
m=Image.new('L',q.size,255);d=ImageDraw.Draw(m);x0=max(0,int(330*s)-0)
b.paste(q,(X,Y));
if X>0:b.paste(q.crop((0,0,4,q.height)).resize((X,q.height)),(0,Y))
if X+q.width<W:b.paste(q.crop((q.width-4,0,q.width,q.height)).resize((W-X-q.width,q.height)),(X+q.width,Y))
if Y>0:b.paste(b.crop((0,Y,W,Y+4)).resize((W,Y)),(0,0))
if Y+q.height<H:b.paste(b.crop((0,Y+q.height-4,W,Y+q.height)).resize((W,H-Y-q.height)),(0,Y+q.height))
d=ImageDraw.Draw(b)
def t(x,y,s,z,c):
    o=Image.new('RGBA',(W,H),0);D=ImageDraw.Draw(o);D.text((x,y),s,font=F(z),fill=(20,12,30,255),anchor='lm',stroke_width=12,stroke_fill=(20,12,30,255));D.text((x,y),s,font=F(z),fill=c+(255,),anchor='lm');o=o.rotate(3,center=(x,y),resample=Image.BICUBIC);b.paste(o,(0,0),o)
t(545,645,'C’ÉTAIT',190,(255,255,255));t(545,825,'PAS MOI',230,(255,214,80))
b.save('style-anime/banniere.jpg',quality=92)
c=Image.new('RGB',(1560,760),'#111');c.paste(b.resize((1280,720)),(0,20));r=l.resize((240,240));k=Image.new('L',(240,240));ImageDraw.Draw(k).ellipse((0,0,239,239),fill=255);c.paste(r,(1300,40),k);z=b.crop((507,508,2053,932)).resize((1100,302));c.paste(l.resize((60,60)),(1300,320),k.resize((60,60)));c.save(A+'ap_logo.jpg');z.save(A+'ap_ban.jpg')
