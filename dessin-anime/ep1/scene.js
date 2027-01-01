const T=window.TEMPS,E=T.E,W=1080,H=1920;
const niv=(q,f)=>{const b=T.B[q]||[];return ((b[f]||0)*2+(b[f-1]||0)+(b[f+1]||0))/4};
const cligne=(t,d=0)=>{const x=(t+d)%2.7;return x<.14?1-Math.abs(x-.07)/.07:0};
const cam=(x,y,z,s,rx=0,ry=0)=>`<g transform="translate(${W/2+rx} ${H/2+ry}) scale(${z}) translate(${-x} ${-y})">${s}</g>`;
const nuit=(o=.62,c='#4450b4')=>`<rect width="${W}" height="${H}" fill="${c}" opacity="${o}" style="mix-blend-mode:multiply"/>`;
const sec=(t,a,d,k)=>t>=a&&t<a+d?[Math.sin(t*90)*k*(1-(t-a)/d),Math.cos(t*77)*k*(1-(t-a)/d)]:[0,0];
const choc=(c1,c2,t,cx=540,cy=800)=>{let s=`<rect width="${W}" height="${H}" fill="${c1}"/>`;for(let i=0;i<22;i++){const a=i/22*6.283+t*.25,b=a+.14;s+=`<path d="M${cx} ${cy}L${cx+Math.cos(a)*1900} ${cy+Math.sin(a)*1900}L${cx+Math.cos(b)*1900} ${cy+Math.sin(b)*1900}Z" fill="${c2}"/>`}return s};
function couloir(){let s=`<rect x="-900" y="-400" width="4200" height="1900" fill="#e9a66b"/>`;for(let x=-900;x<3300;x+=120)s+=`<rect x="${x}" y="-400" width="60" height="1900" fill="#e39a5c"/>`;
 s+=re(-900,1180,4200,320,0,'#8f4f3c')+pa('M-900 1215H3300','none',7);for(let x=-840;x<3300;x+=210)s+=re(x,1250,160,190,10,'#a05f48',6);
 const cadre=(x,y,w,h,f)=>re(x-16,y-16,w+32,h+32,6,'#c98a2c')+re(x,y,w,h,2,'#bfe3ef',5)+f;
 s+=cadre(60,620,230,280,g('translate(175 800) scale(.5)',tetePapa({oeil:1,sourire:.6,t:0})))+cadre(470,560,200,240,g('translate(570 705) scale(.44)',teteMaman({oeil:1,sourire:1,t:0})))+cadre(1560,600,230,270,g('translate(1675 770) scale(.48)',teteNino({oeil:1,sourire:1.2,t:0})));
 s+=re(840,480,430,1020,10,'#6c3a4a')+re(890,540,330,400,8,'#7f4858',6)+re(890,990,330,440,8,'#7f4858',6)+el(1222,1010,20,20,'#ffcf4a');
 s+=re(-900,1500,4200,900,0,'#c77d4f')+pa('M-900 1500H3300','none',9);for(let y=1590,i=0;y<2400;y+=120,i++){s+=pa(`M-900 ${y}H3300`,'none',5,'#8a4f33');for(let x=-900+i%2*200;x<3300;x+=400)s+=pa(`M${x} ${y-(i?120:90)}V${y}`,'none',5,'#8a4f33')}
 return s+re(1350,1390,130,120,10,'#4b8f8c')+[-60,-25,10,45].map(a=>g(`translate(1415 1395) rotate(${a})`,pa('M0 0C-34-70-24-170 0-220C24-170 34-70 0 0Z','#3f9d5a'))).join('')}
function frigoOuvert(t){return re(0,-880,420,880,24,'#dce8f5')+re(30,-850,360,620,12,'#fdfbe2',6)+pa('M30-660H390M30-450H390','none',8,'#9fb8cc')+re(30,-210,360,180,12,'#cfe0ef',6)+
 re(70,-770,70,110,10,'#6fbf73',6)+re(160,-740,80,80,8,'#ff9a5c',6)+el(310,-700,44,38,'#e8505b',6)+re(64,-520,110,70,8,'#ffe27a',6)+(t<E.clic?g('translate(280 -500)',yaourt()):'')}
function cuisine(t,ouv,lum){let s=`<rect x="-700" y="-400" width="2600" height="1900" fill="#ffe3a6"/>`;
 for(let y=760;y<1500;y+=92)for(let x=-700;x<1900;x+=92)s+=`<rect x="${x}" y="${y}" width="84" height="84" rx="6" fill="${((x+y)/92|0)%2?'#9fd8d2':'#b6e5df'}"/>`;
 s+=re(40,300,330,400,10,lum?'#2a3a86':'#22306f')+el(270,420,52,52,'#fff3c4',0)+el(246,408,46,46,lum?'#2a3a86':'#22306f',0)+pa('M205 300V700M40 500H370','none',10)+pa('M20 290Q110 470 20 700ZM390 290Q300 470 390 700Z','#ff8a7a');
 s+=el(560,420,92,92,'#fff')+pa(`M560 420V355M560 420L${560+48*Math.sin(1.05)} ${420-48*Math.cos(1.05)}`,'none',10)+el(560,420,8,8,INK,0);
 s+=re(-700,1130,1220,380,0,'#f08a5d')+re(-700,1080,1250,60,12,'#7c4a5e')+[-380,-80,220].map(x=>re(x,1180,260,270,12,'#f7a072',6)+el(x+225,1310,13,13,'#ffcf4a',5)).join('');
 s+=re(90,980,130,100,14,'#e8505b')+pa('M220 1000q46 10 0 54','none',12)+re(300,960,60,120,10,'#5aa9e6',6);
 s+=`<rect x="-700" y="1500" width="2600" height="900" fill="#d98a66"/>`;for(let i=-10;i<20;i++)s+=pa(`M${540+i*130} 1500L${540+i*300} 2400`,'none',5,'#b56a4c');s+=[1580,1700,1880,2120].map(y=>pa(`M-700 ${y}H1900`,'none',5,'#b56a4c')).join('')+pa('M-700 1500H1900','none',9);
 s+=g('translate(640 1500)',ouv>.02?frigoOuvert(t)+pa(`M420-880L${420+230*ouv} ${-920-30*ouv}V${30*ouv+20}L420 0Z`,'#eaf2fa')+pa(`M${420+190*ouv}-560V-400`,'none',14,'#8fa4b8'):re(0,-880,420,880,24,'#eef4fb')+pa('M0-560H420','none',8)+pa('M46-500V-360M46-760V-620','none',20)+pa('M46-500V-360M46-760V-620','none',9,'#9fb2c6')+re(200,-800,90,80,4,'#ffe27a',5)+pa('M220-780h50M220-760h36','none',5));
 return s}
function cri(txt,x,y,k,c='#ffde3b',r=-8,s=150){return k<=0?'':g(`translate(${x} ${y}) rotate(${r}) scale(${bk(k)})`,`<text text-anchor="middle" font-family="Titre" font-size="${s}" fill="${c}" stroke="${INK}" stroke-width="22" stroke-linejoin="round" paint-order="stroke">${txt}</text>`)}
// --- plans ---
function plan(t,f){const bn=niv('nino',f),bm=niv('maman',f),bp=niv('papa',f);
if(t<E.cuisine){const gel=t>=E.crac,u=Math.min(t,E.crac),ph=u/.36*Math.PI,x=180+u*175,a=Math.sin(ph),z=gel?mix(1,1.5,ez(pr(t,E.crac,.25))):1+.04*t,
 h=gel?0:Math.abs(Math.cos(ph))*-10,lift=v=>Math.max(0,v)*58,ca=t>E.crac+1;
 const o={t,b:bn,oeil:gel?(ca?.8:1.35):1,pup:gel&&!ca?.45:1,reg:gel?(ca?[0,1]:[Math.sin(t*9)>0?1:-1,0]):[t>1.9&&t<3?0:1,.1],cligne:gel?0:cligne(t),sour:gel?(ca?-.2:1.6):.4,ang:ca?-1:0,grimace:gel&&!ca,sourire:ca?-.6:.7,lid:ca?.3:0,bob:h,ty:gel?0:a*4,tr:gel?0:a*3,pen:gel?0:4,
  pieds:gel?[-70,0,60,-46]:[-44+a*40,-lift(a),44-a*40,-lift(-a)],g:gel?[-170,-470]:[-96,-380+a*16],d:gel?[170,-470]:[104,-380-a*16],pg:-40,pd:40};
 const [sx,sy]=sec(t,E.crac,.5,16);
 return cam(mix(x+120,x,gel?1:0),gel?mix(1010,1060,ez(pr(t,E.crac,.25))):1000,z,couloir()+(gel?pa(`M${x-10} 1512l40 22 36-20 44 24 40-18`,'none',9):'')+el(x,1508,140,20,INK,0,'opacity=".3"')+g(`translate(${x} 1500)`,nino(o)),sx,sy)+nuit(.58,'#5a66d6')+
 `<radialGradient id="lun"><stop stop-color="#cfd8ff" stop-opacity=".5"/><stop offset="1" stop-color="#cfd8ff" stop-opacity="0"/></radialGradient><ellipse cx="540" cy="1050" rx="620" ry="760" fill="url(#lun)" style="mix-blend-mode:soft-light"/>`+(gel&&t<E.crac+1?cri('CRAAAC !',540,1740,pr(t,E.crac+.03,.16)*1,'#ffde3b',-6):'')}
if(t<E.visage){const p=ez(pr(t,E.porte,.5)),x=380;
 return cam(540,mix(1000,980,p),1+.05*p,cuisine(t,p,0)+el(x,1508,140,20,INK,0,'opacity=".3"')+g(`translate(${x} 1500)`,nino({t,reg:[1,-.1],sour:p,oeil:1+.15*p,sourire:.5+p,cligne:cligne(t,1),g:[-90,-300],d:[mix(230,300,p),mix(-420,-470,p)],pen:3,b:0})))+`<radialGradient id="fri" gradientUnits="userSpaceOnUse" cx="850" cy="1000" r="1150"><stop stop-color="#fff" /><stop offset="${.05+.3*p}" stop-color="${p>0?'#fff3c4':'#4a56c0'}"/><stop offset="${.35+.45*p}" stop-color="#6a70cc"/><stop offset="1" stop-color="#3d48ad"/></radialGradient><rect width="${W}" height="${H}" fill="${p>0?'url(#fri)':'#4a56c0'}" opacity="${mix(.72,.9,p)}" style="mix-blend-mode:multiply"/>`+(p>0?`<radialGradient id="ha"><stop stop-color="#fff3b0" stop-opacity="${.55*p}"/><stop offset="1" stop-color="#fff3b0" stop-opacity="0"/></radialGradient><ellipse cx="850" cy="1000" rx="620" ry="760" fill="url(#ha)"/>`:'')}
const L3=T.L.find(l=>l.k=='n3');
if(t<E.clic){if(t<L3.a+.72){return choc('#5b2f86','#6d3c9c',t,540,900)+cam(0,-470,1.75+.1*pr(t,E.visage,1),nino({t,b:bn,etoile:1,sour:1.2,rouge:1,sourire:1.2,g:[-120,-330],d:[120,-330],pg:-30,pd:30}),0,-40)+`<radialGradient id="ec" cy=".3"><stop stop-color="#fff3b0" stop-opacity=".5"/><stop offset="1" stop-color="#fff3b0" stop-opacity="0"/></radialGradient><rect width="${W}" height="${H}" fill="url(#ec)" style="mix-blend-mode:screen"/>`}
 const k=pr(t,L3.a+.72,1.6),m=ez(pr(t,E.main,.6));let s=choc('#ffcf4a','#ffe08a',t*2,540,860);
 s+=re(-20,1160,1120,70,0,'#cfe6f5')+`<rect y="1230" width="1080" height="700" fill="#8fc1de"/>`;
 s+=el(540,1160,200,22,INK,0,'opacity=".25"')+g(`translate(540 ${960+Math.sin(t*3)*6}) scale(${mix(3.1,3.9,ez(k))}) rotate(${Math.sin(t*2.2)*2})`,yaourt());
 for(let i=0;i<7;i++){const q=(t*1.1+i*.37)%1,a=i*2.4;s+=`<path transform="translate(${540+Math.cos(a)*360} ${850+Math.sin(a)*380}) scale(${Math.sin(q*Math.PI)*1.5})" d="M0-40L8-8 40 0 8 8 0 40-8 8-40 0-8-8Z" fill="#fff"/>`}
 if(m>0){const hx=mix(-150,330,m),hy=mix(1700,1010,m);s+=membre(-200,1900,hx,hy,130,'#22b3a6',60)+el(hx+20,hy,78,70,'#f0b48a',11)+[-34,0,34].map((d,i)=>membre(hx+50,hy+d,hx+128+i%2*12,hy+d*1.15+Math.sin(t*14+i)*6,32,'#f0b48a',0)).join('')}
 return s}
if(t<E.n4){const k=ez(pr(t,E.clic+.5,.14)),[sx,sy]=sec(t,E.clic+.5,.5,26);const o={t,oeil:1.4,pup:.4,reg:[-1,0],sour:1.8,grimace:1,goutte:1,g:[-120,-330],d:[130,-380],tient:yaourt(),bob:Math.sin(t*60)*2};
 if(k<=0)return cam(540,1000,1,cuisine(t,1,1)+g('translate(560 1500)',nino({...o,reg:[1,0]})));
 return choc('#c92a4b','#dc3f5f',t,540,820)+cam(0,-545,mix(1.3,1.95,k)+.12*pr(t,E.clic+.64,.9),maman({t,b:bm,lid:.38,ang:1.1,sour:-.4,sourire:-.7,oeil:1,reg:[0,0],g:[70,-300],d:[-70,-270]}),sx,sy)}
const fondC=(z,x,y,s,r)=>cam(x,y,z,cuisine(t,1,1)+s,r?.[0],r?.[1]);
if(t<E.m2)return fondC(1.55+.05*pr(t,E.n4,2),600,960,g('translate(600 1500)',nino({t,b:bn,oeil:1.2,pup:.6,reg:[-.9+(Math.sin(t*5)>.6?1.6:0),0],sour:1.3,goutte:1,sourire:.2,tr:Math.sin(t*9)*3,g:[-150+Math.sin(t*11)*14,-400],d:[130,-380],tient:yaourt(),cligne:cligne(t),pg:-30})));
if(t<E.n5)return fondC(1.4,300,930,g('translate(300 1500)',maman({t,b:bm,lid:.35,ang:.5,sour:bm>.1?.5:0,sourire:-.5,reg:[.9,0],tr:4,g:[70,-300],d:[-70,-270],cligne:cligne(t)})));
const E5=T.L.find(l=>l.k=='n5');
if(t<E.m3){const ap=t>E5.b+.05;return fondC(1.7+(ap?.25*ez(pr(t,E5.b,.5)):0),600,920,g('translate(600 1500)',nino({t,b:bn,oeil:1.1,pup:.8,reg:ap?[Math.sin((t-E5.b)*12)>0?1:-1,0]:[-.9,0],sour:.9,rouge:1,grimace:ap,sourire:1,goutte:1,g:[-60,-360],d:[120,-370],tient:yaourt(),tr:-6,pg:-50})))}
if(t<E.prend){const n=E.mots.filter(m=>t>=m-.04).length,m=E.mots[Math.max(0,n-1)],z=[1.5,1.9,2.6,3.5][n],[sx,sy]=sec(t,m-.04,.3,22);
 return choc(['#7d1d3f','#a3203f','#c92a35','#e8321f'][n],['#8d2749','#b52f4d','#dd4047','#ff5a36'][n],t*(1+n),540,820)+cam(0,mix(-530,-570,n/3),z,maman({t,b:bm*1.1,lid:.3,ang:1.6,sour:-.9,sourire:-1,oeil:1+.08*n,pup:1-.16*n,g:[70,-300],d:[-70,-270]}),sx,sy)}
const E4=T.L.find(l=>l.k=='m4');
if(t<E.pot){const p=ez(pr(t,E.prend,.4)),c=bk(pr(t,E.cuillere+.1,.25)),o=pr(t,E.ouvre,.3),xm=mix(150,290,p);
 return fondC(1.12+.1*pr(t,E.cuillere,3),500,1010,el(xm,1508,150,20,INK,0,'opacity=".3"')+el(770,1508,130,20,INK,0,'opacity=".3"')+
 g('translate(770 1500)',nino({t,oeil:p>.5?1.15:1.2,reg:[-1,p>.9&&t<E.ouvre?-.1:.1],sour:t>E4.a?1.4:.4,sourire:-.4,b:t>E4.a&&t<E4.a+1?.25:0,g:[-110,-260],d:[mix(0,120,p),mix(-400,-250,p)],cligne:cligne(t),tient:p<.35?yaourt():''}))+
 g(`translate(${xm} 1500)`,maman({t,b:bm,lid:.15,ang:t<E4.a?.4:-.4,sour:.4,sourire:.8,reg:[t>E4.a?.2:1,t>E4.a?.5:0],cligne:cligne(t,.7),g:c>0?[-180,-440-30*c]:[60,-290],d:p<.35?[200*p*2,-380]:[120,-330],pg:c>0?-40:40,tient:p>=.35?yaourt({ouvert:o>0}):''})+(c>0?g(`translate(-180 ${-500-30*c}) rotate(${-14+Math.sin(t*3)*4}) scale(${c*1.35})`,cuillere):''))+(o>0?g(`translate(${xm+120+o*130} ${1085-o*330+o*o*200}) rotate(${o*400})`,pa('M-50 0Q0-16 50 0Q0 12-50 0Z','#ff6f61',6)):''))}
if(t<E.cri){const d=ez(pr(t,E.mot,.35)),q=t<E.mot;let s=choc('#3b3f8f','#454aa3',t*.6,540,900);
 s+=g(`translate(540 ${mix(980,1500,d)}) scale(${mix(1,.9,d)})`,el(0,0,430,400,'#f4f7fb',14)+el(0,10,352,326,'#dfe7f1',10)+el(0,46,300,262,'#c8d4e3',0)+pa('M-190 120q50-40 90 0M70 180q40-26 90-6M-40-60q30-16 50 0','none',16,'#fffdf3')+(q?cri('VIDE !',0,40,pr(t,E.pot+.3,.18),'#ff6f61',-8,190):''));
 if(d>0)s+=g(`translate(540 ${mix(1150,760,d)}) rotate(${mix(-30,-4,d)+Math.sin(t*2)*1.2}) scale(${d})`,re(-400,-290,800,580,10,INK,0,'opacity=".3" transform="translate(18 22)"')+re(-400,-290,800,580,10,'#ffe96b')+['Merci,','il était très bon.','Papa.'].map((l,i)=>`<text x="${i==2?330:-340}" y="${-130+i*150}" text-anchor="${i==2?'end':'start'}" font-family="Main" font-size="92" font-weight="700" fill="#2b2f77">${l}</text>`).join('')+pa('M-60 205q40-44 70 0q30-44 70 0q-20 60-70 70q-50-10-70-70Z','#ff6f61',6));
 return s}
if(t<E.lit){const [sx,sy]=sec(t,E.cri,1.4,24),z=1+.1*pr(t,E.cri,1.2);return choc('#e8321f','#ffb52e',t*2,540,1000)+cam(540,1010,z,
 g('translate(770 1500) scale(1.12)',nino({t,b:bn,cri:1,oeil:1.25,pup:.55,ang:1.5,sour:.3,sourire:-1,g:[-170,-470],d:[170,-480],pg:-30,pd:30,bob:Math.sin(t*50)*3}))+g('translate(290 1510) scale(1.08)',maman({t,b:bm,cri:1,oeil:1.2,pup:.55,ang:1.6,sour:.2,sourire:-1,g:[-190,-520],d:[190,-520],pg:-40,pd:40,bob:Math.cos(t*50)*3})),sx,sy)+cri('PAPA !',760,420,pr(t,T.L.find(l=>l.k=='x1').a,.12),'#ffde3b',7,180)+cri('GÉRARD !',390,610,pr(t,T.L.find(l=>l.k=='x2').a,.12),'#ff9ccc',-8,190)}
// chambre de papa
{const ou=pr(t,E.lit+.35,.18),P=T.L.find(l=>l.k=='p1'),ap=t>P.b,y=ap?mix(0,46,ez(pr(t,P.b+.05,.3))):0;
 let s=`<rect x="-200" y="-200" width="1500" height="2400" fill="#7c6bb8"/>`;for(let x=-160;x<1300;x+=150)for(let j=0;j<14;j++)s+=el(x+j%2*75,-100+j*150,11,11,'#9384cd',0);
 s+=re(70,620,940,720,60,'#a5583b')+re(130,690,820,600,40,'#bd6b4a',6)+re(190,930,700,360,90,'#fff')+g(`translate(540 ${1010+y}) rotate(${Math.sin(t*1.6)*2}) scale(1.35)`,tetePapa({t,b:bp,yaourt:1,oeil:1.1,cligne:ou<1?1-ou:0,pup:.75,reg:ap?[0,.1]:[Math.sin(t*6)>0?.9:-.9,0],sour:ou?1:0,sourire:ap?.9:.1}));
 s+=pa(`M-60 2000V1330Q100 1230 300 1270Q540 1220 780 1270Q980 1230 1140 1330V2000Z`,'#4fa3e0')+pa('M-60 1420Q240 1320 540 1370T1140 1420','none',10,'#2f7fc0');for(let i=0;i<9;i++)s+=el(40+i*125,1560+i%2*130,26,26,'#8fcbf5',0);
 s+=el(360,1275+y*.3,40,32,'#f2b690')+el(720,1275+y*.3,40,32,'#f2b690');
 const c=pr(t,E.cling-.25,.3);s+=g(`translate(${800+c*60} ${1180+c*c*330}) rotate(${30+c*150}) scale(1.7)`,cuillere);
 const ir=pr(t,E.iris,.6),z=1.02+.05*pr(t,E.lit,2);s=cam(540,960,z,s);
 if(ir>0){const r=mix(1250,ir<.75?0:0,ez(ir));const R=ir<.55?mix(1250,215,ez(ir/.55)):ir<.8?215:mix(215,0,ez((ir-.8)/.2));s+=`<path fill-rule="evenodd" fill="#15102a" d="M0 0H1080V1920H0ZM${540-R} 1010a${R} ${R} 0 1 0 ${2*R} 0a${R} ${R} 0 1 0 ${-2*R} 0Z"/>`}
 if(t>=E.fin){const k=t-E.fin;s=choc('#15102a','#1f1840',t*.5,540,900)+g(`translate(540 ${1010}) scale(${1.35*bk(k/.3)}) rotate(${Math.sin(t*5)*4})`,teteNino({t,oeil:1.1,reg:[0,0],sour:.8,sourire:1.4,rouge:1,cligne:k>.75&&k<.95?1:0}))+cri('NINO',540,560,pr(k,.1,.2),'#ffde3b',-4,260)+cri('LA SUITE BIENTÔT',540,1450,pr(k,.3,.2),'#fff',0,104)}
 return s}}
const COUL={nino:'#ffde3b',maman:'#ff9ccc',papa:'#8fdcff'};
const ST=[];for(const l of T.L){if(l.k[0]=='x'||l.k=='m5')continue;const m=l.t.split(' ');let c=[],b='';for(const w of m){if(b&&((b+' '+w).length>22||/[.:,!?]$/.test(b)&&b.length>5)&&!/^[!?:]$/.test(w)){c.push(b);b=w}else b=b?b+' '+w:w}c.push(b);const n=c.reduce((a,x)=>a+x.length+2,0);let a=l.a;for(const x of c){const d=(l.b-l.a)*(x.length+2)/n;ST.push({a,b:a+d,t:x,q:l.q});a+=d}ST[ST.length-1].b+=.15}
function sous(t){const s=ST.find(s=>t>=s.a&&t<s.b);if(!s)return'';const k=.85+.15*bk(pr(t,s.a,.12));return g(`translate(540 1610) scale(${k})`,`<text text-anchor="middle" font-family="Gras" font-weight="800" font-size="88" fill="${COUL[s.q]}" stroke="${INK}" stroke-width="22" stroke-linejoin="round" paint-order="stroke">${s.t}</text>`)}
window.image=f=>{uid=0;const t=f/T.fps;document.getElementById('s').innerHTML=plan(t,f)+sous(t)};
