# python montage_long.py SORTIE [t…] : photos réelles + textes + sous-titres, 1920x1080 30 i/s. Repères : minutage.json
import json,sys,subprocess,re,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
from multiprocessing import Pool
from functools import lru_cache
W,H,FPS=1920,1080,30;M=json.load(open('minutage.json'));FIN=M[-1]['t']+M[-1]['d']+3.5;FT='../../fonts/'
OR,RO,BL=(255,198,46),(255,72,72),(255,255,255)
CR={'steels07':'Stocksbridge, CC BY-SA 3.0 · 2007','2012':'Mattythewhite, CC BY-SA 3.0 · 2012','2013':'Whassuo, CC BY-SA 4.0 · 2013','2015':'Pioeb, CC BY-SA 4.0 · 2015','westham':'Egghead06, CC BY-SA 4.0 · 2016','trophee':'Peter Woodentop, CC BY-SA 2.0 · 2016','famille':'Peter Woodentop, CC BY-SA 2.0 · 2016','2017':'@cfcunofficial, CC BY-SA 2.0 · 2017','c3':'@cfcunofficial, CC BY-SA 2.0 · 2017','2018':'@cfcunofficial, CC BY-SA 2.0 · 2018','2019':'@cfcunofficial, CC BY 2.5 · 2019','hills':'Arne Müseler, CC BY-SA 2.0 · 2023','king':'Arne Müseler, CC BY-SA 3.0 · 2023','kingin':'Pottercomuneo, CC BY-SA 4.0','parade':'Timfilbert, CC BY-SA 4.0 · 2024','mu':'Ardfern, CC BY-SA 4.0 · 2017','ang':'Voltmetro, CC BY-SA 4.0 · 2018','stocks':'geograph, CC BY-SA 2.0'}
ANC=set('2012 2013 2015 westham famille 2017 c3 2018 2019'.split())
def q(l,mot,n=0):
    if mot=='':return M[l]['t']-.2
    c=[x for x in M[l]['mots'] if x[0].lower().startswith(mot.lower())];return c[n][1]
# (début, photo, mode F=plein écran G/D=cadre à gauche/droite, centre x,y, zoom début, zoom fin)
P=[(0,'trophee','F',.5,.45,1.0,1.18),(q(0,'Au'),'trophee','F',.5,.6,1.9,2.25),(q(0,'Quelques'),'2012','D',.55,.2,1.3,1.45),(q(0,'et',0),'steels07','D',.704,.27,3.2,3.5),
(q(1,''),'2015','G',.5,.2,1.5,1.75),(q(2,''),'hills','F',.5,.5,1.0,1.15),(q(2,'Il'),'hills','F',.48,.5,1.7,1.95),(q(2,'Mais'),'hills','F',.5,.5,1.35,1.2),
(q(3,''),'steels07','G',.5,.45,1,1.12),(q(3,'Alors'),'steels07','G',.704,.3,2.0,2.3),(q(4,''),'steels07','D',.704,.25,3.3,3.7),(q(4,'Six'),'steels07','D',.704,.25,4.2,4.4),
(q(5,''),'steels07','G',.5,.45,1.25,1.12),(q(5,'Il'),'steels07','G',.704,.3,2.4,2.9),(q(6,''),'steels07','D',.704,.27,3.0,3.3),(q(6,'Un'),'2012','D',.55,.2,1.05,1.3),
(q(7,''),'king','F',.5,.5,1.0,1.18),(q(7,'Il'),'2012','D',.6,.16,1.6,1.9),(q(8,''),'2013','G',.45,.22,1.1,1.3),(q(8,'Il'),'2013','G',.42,.17,2.0,2.3),
(q(9,''),'2013','D',.42,.17,1.7,1.5),(q(9,'La'),'kingin','F',.35,.5,1.0,1.1),(q(10,''),'westham','F',.35,.6,1.0,1.18),(q(10,'Et'),'2015','G',.5,.2,1.3,1.5),
(q(11,''),'2015','D',.5,.2,1.5,1.8),(q(11,'Huit'),'c3','G',.27,.17,1.9,2.2),(q(11,'Il'),'2015','D',.5,.13,2.5,2.8),
(q(12,''),'king','F',.5,.45,1.6,1.85),(q(12,'Vardy'),'2017','F',.235,.25,1.3,1.6),(q(12,'But'),'c3','G',.27,.14,2.1,2.5),
(q(13,''),'westham','F',.6,.5,1.35,1.2),(q(13,'Le'),'trophee','F',.5,.5,1.1,1.5),(q(13,'Vardy'),'famille','F',.4,.25,1.35,1.6),
(q(14,''),'2018','F',.7,.75,1.5,1.7),(q(14,'À'),'2019','D',.5,.15,1.2,1.45),(q(14,'En'),'2019','G',.5,.1,2.0,2.25),
(q(15,''),'parade','F',.6,.35,1.0,1.18),(q(15,'Depuis'),'2019','D',.5,.15,1.5,1.3),
(q(16,''),'steels07','G',.704,.25,3.2,3.5),(q(16,'On',1),'2012','G',.55,.18,1.6,1.8),(q(16,'Lui,'),'2015','G',.5,.17,1.8,2.1),(q(16,'Et'),'trophee','F',.5,.55,1.3,1.5),(q(16,'Ici,'),'LOGO','F',.5,.5,1.0,1.05)]
if True:
    import os
    if os.path.exists('photos/stocks.jpg'):P=[(a,'stocks','F',.5,.55,1.0,1.15) if abs(a-q(5,''))<.01 else (a,*r) for a,*r in P]
# (début, fin, texte, taille, couleur, y) ; x suit le cadre
T=[(.3,q(0,'Dans'),'MAI 2016',200,BL,.42),(q(0,'Ils'),q(0,'Quelques')-.1,'CHAMPIONS D’ANGLETERRE',190,OR,.40),(q(0,'fabriquait')-.1,q(0,'et')-.05,'OUVRIER',190,BL,.42),(q(0,'bracelet'),q(1,'')-.05,'BRACELET\nÉLECTRONIQUE',150,RO,.36),
(q(1,'légende')-.1,q(2,'')-.1,'LÉGENDE',230,OR,.40),(q(2,'Sheffield'),q(2,'Son'),'SHEFFIELD',240,BL,.40),(q(2,'seize'),q(2,'Trop'),'16 ANS',300,BL,.36),(q(2,'Trop'),q(2,'Pour'),'TROP PETIT',300,RO,.36),
(q(3,'huitième'),q(3,'Là-bas'),'8e\nDIVISION',210,BL,.30),(q(3,'l’usine') if any(x[0].startswith('l’usine') for x in M[3]['mots']) else q(3,"l'usine"),q(4,'')-.1,'L’USINE\nLE JOUR',200,OR,.30),
(q(4,'deux'),q(4,'Vardy'),'2007',340,BL,.34),(q(4,'condamne'),q(4,'Six'),'CONDAMNÉ',200,RO,.40),(q(4,'Six'),q(5,'')-.1,'6 MOIS\nDE BRACELET',180,RO,.32),
(q(5,'sort'),q(5,'Il'),'REMPLACÉ',190,BL,.40),(q(5,'fonce'),q(6,'')-.1,'COUVRE-FEU',180,RO,.40),(q(6,'Halifax'),q(6,'Un'),'HALIFAX\n15 000 £',200,BL,.30),(q(6,'Fleetwood'),q(6,'Cette'),'FLEETWOOD',190,BL,.40),(q(6,'trente'),q(7,'')-.1,'31 BUTS',270,OR,.38),
(q(7,'million'),q(7,'Il'),'1 000 000 £',300,OR,.37),(q(7,'vingt'),q(8,'')-.1,'25 ANS\nDÉBUTANT PRO',180,BL,.32),(q(8,'Cinq'),q(8,'Les'),'5 BUTS',270,RO,.38),(q(8,'quitter'),q(9,'')-.1,'TOUT\nQUITTER ?',210,RO,.30),
(q(9,'tu'),q(9,'Alors'),'« ACCROCHE-TOI »',150,OR,.42),(q(9,'seize'),q(9,'et',-1),'16 BUTS',280,OR,.38),(q(9,'et',-1),q(10,'')-.1,'PREMIER LEAGUE',230,BL,.40),
(q(10,'cent'),q(10,'Tout'),'140 JOURS DERNIERS',210,RO,.40),(q(10,'sept'),q(10,'Ils'),'7 VICTOIRES\nSUR 9',200,OR,.30),(q(10,'Ils'),q(11,'')-.1,'SAUVÉS',260,BL,.38),
(q(11,'marque'),q(11,'Puis'),'1',560,OR,.22),(q(11,'Puis'),q(11,'Puis',1),'2',560,OR,.22),(q(11,'Puis',1),q(11,'Huit'),'3',560,OR,.22),(q(11,'Huit'),q(11,'neuf'),'8',560,OR,.22),(q(11,'neuf'),q(11,'dix'),'9',560,OR,.22),(q(11,'dix'),q(11,'Il'),'10',560,OR,.22),(q(11,'record'),q(12,'')-.1,'RECORD\nÉGALÉ',230,BL,.30),
(q(12,'Manchester'),q(12,'Vingt-quatrième'),'LEICESTER — MAN UNITED',180,BL,.41),(q(12,'Vingt-quatrième'),q(12,'Vardy'),'24e MINUTE',290,BL,.37),(q(12,'But'),q(12,'Onze'),'BUT !',430,OR,.28),(q(12,'Onze'),q(13,'')-.1,'11 MATCHS\nDE SUITE',220,OR,.30),
(q(13,'cinq'),q(13,'Le'),'5 000 CONTRE 1',290,RO,.37),(q(13,"c'est"),q(13,'Vardy'),'CHAMPIONS',330,OR,.36),(q(13,'vingt-quatre'),q(13,'et'),'24 BUTS',260,OR,.64),(q(13,'joueur'),q(14,'')-.1,'JOUEUR DE L’ANNÉE',210,BL,.66),
(q(14,'resté'),q(14,'À'),'IL RESTE',290,BL,.37),(q(14,'trente-trois'),q(14,'En'),'33 ANS\nMEILLEUR\nBUTEUR',190,OR,.24),(q(14,'Coupe'),q(15,'')-.1,'COUPE\nD’ANGLETERRE',170,OR,.33),
(q(15,'cinq'),q(15,'et'),'500 MATCHS',300,BL,.37),(q(15,'deux',-1),q(15,'Depuis'),'200 BUTS',320,OR,.36),(q(15,'Burnley'),q(16,'')-.1,'BURNLEY\n2026',230,BL,.30),
(q(16,'petit')-.3,q(16,'On',1),'TROP PETIT',190,RO,.40),(q(16,'tard')-.3,q(16,'Lui,'),'TROP TARD',200,RO,.40),(q(16,'courir')-.3,q(16,'Et'),'IL COURT\nENCORE',210,OR,.30),(q(16,'Et'),q(16,'Et',1),'ET TOI, QUI ?',260,BL,.38),(q(16,'Et',1),q(16,'Ici,'),'ABONNE-TOI',300,OR,.37)]
@lru_cache(None)
def fo(n,z):return ImageFont.truetype(FT+n,z)
def chem(k):
    if k=='LOGO':return '../banniere-destins-de-cracks.jpg'
    return ('../vardy/photos/' if k in ANC else 'photos/')+k+('.png' if k=='2012' else '.jpg')
@lru_cache(3)
def img(k):
    a=Image.open(chem(k)).convert('RGB')
    if a.width<700:a=a.resize((a.width*4,a.height*4),Image.LANCZOS).filter(ImageFilter.UnsharpMask(4,60,2))
    return a
def vue(a,w,h,fx,fy,z):
    s=max(w/a.width,h/a.height)*z;cw,ch=w/s,h/s;x=min(max(fx*a.width-cw/2,0),a.width-cw);y=min(max(fy*a.height-ch*.42,0),a.height-ch)
    return a.transform((w,h),Image.AFFINE,(cw/w,0,x,0,ch/h,y),Image.BICUBIC)
def cercle(im,a,w,h,fx,fy,z,x0,y0):
    s=max(w/a.width,h/a.height)*z;cw,ch=w/s,h/s;x=min(max(fx*a.width-cw/2,0),a.width-cw);y=min(max(fy*a.height-ch*.42,0),a.height-ch)
    X,Y,r=x0+(.7045*a.width-x)*s,y0+(.255*a.height-y)*s,.062*a.height*s;d=ImageDraw.Draw(im);d.ellipse((X-r,Y-r*1.15,X+r,Y+r*1.15),outline=OR,width=7)
    d.text((X,max(Y-r*1.15-12,y0+44)),'VARDY',font=fo('titre.ttf',58),fill=OR,anchor='ms',stroke_width=4,stroke_fill=(0,0,0))
@lru_cache(3)
def flou(k):
    a=vue(img(k),480,270,.5,.4,1.3).filter(ImageFilter.GaussianBlur(14)).resize((W,H),Image.BICUBIC);return ImageEnhance.Brightness(ImageEnhance.Color(a).enhance(.7)).enhance(.33)
@lru_cache(1)
def voile():
    y=np.linspace(0,1,H)[:,None];x=np.linspace(-1,1,W)[None];g=1-.55*np.clip((y-.62)/.38,0,1)-.22*np.clip(.18-y,0,1)/.18-.18*x**2;return Image.fromarray((np.clip(g,0,1)*255).astype('uint8'))
ez=lambda x:1-(1-min(max(x,0),1))**3
def groupes():
    G=[]
    for l in M:
        c=[]
        for i,(m,t) in enumerate(l['mots']):
            if c and (len(' '.join(x[0] for x in c))+len(m)>40 or (c[-1][0][-1] in '.?!:,' and len(c)>2)) and not m in '?!:':G.append((c[0][1],t,' '.join(x[0] for x in c)));c=[]
            c.append((m,t))
        G.append((c[0][1],l['t']+l['d']+.1,' '.join(x[0] for x in c)))
    return G
G=groupes()
def texte(im,s,cx,y,f,col,k):
    f=fo('titre.ttf',int(f*(1.14-.14*k)));L=s.split('\n');h=f.size*.95;c=Image.new('RGBA',(W,H),0);d=ImageDraw.Draw(c)
    for i,l in enumerate(L):d.text((cx,y+i*h),l,font=f,fill=(0,0,0,230),anchor='mt')
    c=c.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(4)).resize((W,H));d=ImageDraw.Draw(c)
    for i,l in enumerate(L):d.text((cx,y+i*h),l,font=f,fill=col+(255,),anchor='mt')
    if k<1:c.putalpha(c.getchannel('A').point(lambda v:int(v*min(1,k*1.5))))
    im.paste(c,(0,0),c)
def image(n):
    t=n/FPS;i=max(j for j,p in enumerate(P) if p[0]<=t+.001 or j==0);a,k,m,fx,fy,z0,z1=P[i];b=P[i+1][0] if i+1<len(P) else FIN;u=(t-a)/(b-a);z=z0+(z1-z0)*u;cx=W/2
    if m=='F':im=Image.composite(vue(img(k),W,H,fx,fy,z),Image.new('RGB',(W,H)),voile())
    else:
        im=flou(k).copy();pw,ph=(1060,760) if k=='steels07' else (760,900);e=int(40*(1-ez((t-a)/.5)));vide=not any(s<b-.1 and f>a+.1 for s,f,*_ in T);x=(W-pw)//2 if vide else 90-e if m=='G' else W-90-pw+e;y=(H-ph)//2-20;im.paste((240,240,240),(x-8,y-8,x+pw+8,y+ph+8));im.paste(vue(img(k),pw,ph,fx,fy,z),(x,y));cercle(im,img(k),pw,ph,fx,fy,z,x,y) if k=='steels07' else 0;cx=(W+x+pw)/2 if m=='G' else x/2
    larg=W-160 if m=='F' else (W-pw-90)-90
    if k!='LOGO':
        for s,f,x,z,c,y in T:
            if s<=t<f:
                while max(fo('titre.ttf',z).getlength(l) for l in x.split('\n'))>larg:z-=4
                texte(im,x,cx,y*H,z,c,ez((t-s)/.25))
        d=ImageDraw.Draw(im)
        for s,f,x in G:
            if s-.05<=t<f:
                fn=fo('bold.ttf',52);d.text((W/2,H-64),x,font=fn,fill=BL,anchor='ms',stroke_width=5,stroke_fill=(0,0,0));break
        d.text((24,20),'Photo : '+CR[k],font=fo('semi.ttf',24),fill=(235,235,235),stroke_width=2,stroke_fill=(0,0,0))
        d.text((W-24,18),'DESTINS DE CRACKS',font=fo('titre.ttf',34),fill=BL,anchor='rt',stroke_width=2,stroke_fill=(0,0,0))
    o=min(1,(FIN-t)/.8)
    if t-a<.12 and i:im=Image.blend(im,Image.new('RGB',(W,H),(255,255,255)),.22*(1-(t-a)/.12))
    return ImageEnhance.Brightness(im).enhance(o) if o<1 else im
def seg(a):
    w,x,y,out=a;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',f'{out}/s{w}.mp4'],stdin=subprocess.PIPE)
    for n in range(x,y):p.stdin.write(image(n).tobytes())
    p.stdin.close();p.wait()
if __name__=='__main__':
    o=sys.argv[1];ts=[float(x) for x in sys.argv[2:]]
    if ts==[-1]:ts=[p[0]+min(1.9,.8*((P[i+1][0] if i+1<len(P) else FIN)-p[0])) for i,p in enumerate(P)]
    if ts:
        with Pool(4) as p:R=p.map(image,[int(t*FPS) for t in ts])
        s=Image.new('RGB',(5*480,-(-len(R)//5)*270));[s.paste(r.resize((480,270)),(i%5*480,i//5*270)) for i,r in enumerate(R)];s.save(o+'/ap.jpg')
    else:
        N=int(FIN*FPS);c=[N*i//4 for i in range(5)]
        with Pool(4) as p:p.map(seg,[(i,c[i],c[i+1],o) for i in range(4)])
        open(o+'/l.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(4)))
