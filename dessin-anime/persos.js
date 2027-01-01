// Personnages et outils de dessin (SVG). Pieds à (0,0), y vers le haut négatif.
const INK='#1d1430';let uid=0;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k,ez=x=>{x=cl(x);return x*x*(3-2*x)},
bk=x=>{x=cl(x);const c=2.2;return 1+(c+1)*(x-1)**3+c*(x-1)**2},pr=(t,a,d)=>cl((t-a)/d);
const el=(x,y,rx,ry,f,w=7,e='')=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" ${w?`stroke="${INK}" stroke-width="${w}"`:''} ${e}/>`;
const pa=(d,f='none',w=7,c=INK,e='')=>`<path d="${d}" fill="${f}" ${w?`stroke="${c}" stroke-width="${w}"`:''} stroke-linejoin="round" stroke-linecap="round" ${e}/>`;
const re=(x,y,w,h,r,f,s=7,e='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${s?`stroke="${INK}" stroke-width="${s}"`:''} ${e}/>`;
const g=(t,s)=>`<g transform="${t}">${s}</g>`;
function membre(x1,y1,x2,y2,w,c,plie=0){const mx=(x1+x2)/2,my=(y1+y2)/2,l=Math.hypot(x2-x1,y2-y1)||1,nx=-(y2-y1)/l,ny=(x2-x1)/l,
 d=`M${x1} ${y1}Q${mx+nx*plie} ${my+ny*plie} ${x2} ${y2}`;return pa(d,'none',w+13)+pa(d,'none',w,c)}
function oeil(x,y,o,s){const i='o'+uid++,e=o.oeil??1,rx=43*(.9+.1*e),ry=51*Math.max(.06,e*(1-(o.cligne||0)));
 if(ry<9)return pa(`M${x-36} ${y}Q${x} ${y+14} ${x+36} ${y}`,'none',8);
 const r=(o.pup??1)*20,lid=o.lid||0;
 return `<clipPath id="${i}"><ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}"/></clipPath>`+el(x,y,rx,ry,'#fff',0)+`<g clip-path="url(#${i})">`+
 (o.etoile?`<path transform="translate(${x} ${y}) scale(${1.5+.15*Math.sin(o.t*12)}) rotate(${o.t*60})" d="M0-22L6-7 22-6 10 5 14 21 0 12-14 21-10 5-22-6-6-7Z" fill="#ffc933" stroke="${INK}" stroke-width="3"/>`:
 el(x+(o.reg?.[0]||0)*20,y+(o.reg?.[1]||0)*24,r,r*1.15,INK,0)+el(x+(o.reg?.[0]||0)*20+7,y+(o.reg?.[1]||0)*24-9,r*.33,r*.33,'#fff',0))+
 (lid?`<rect x="${x-60}" y="${y-ry-4}" width="120" height="${ry*2*lid}" fill="${s}"/><path d="M${x-60} ${y-ry-4+ry*2*lid}h120" stroke="${INK}" stroke-width="7"/>`:'')+'</g>'+el(x,y,rx,ry,'none',7)}
function bouche(y,o){const b=o.b||0,s=o.sourire??.4;
 if(o.grimace&&b<.12)return pa(`M-52 ${y-8}H52Q50 ${y+26} 0 ${y+28}Q-50 ${y+26} -52 ${y-8}Z`,'#fff',7)+pa(`M-26 ${y-6}V${y+22}M0 ${y-6}V${y+26}M26 ${y-6}V${y+22}M-50 ${y+9}H50`,'none',4);
 if(b<.07)return pa(`M-34 ${y-s*8}Q0 ${y+s*34} 34 ${y-s*8}`,'none',8);
 const rx=(o.cri?52:30)+b*(o.cri?16:12),ry=8+b*(o.cri?78:40),i='b'+uid++,cy=y+ry*.35;
 return `<clipPath id="${i}"><ellipse cx="0" cy="${cy}" rx="${rx}" ry="${ry}"/></clipPath>`+el(0,cy,rx,ry,'#5c1230',0)+`<g clip-path="url(#${i})">${el(0,cy+ry*.85,rx*.75,ry*.6,'#f2617a',0)}${re(-rx,cy-ry-2,rx*2,Math.max(8,ry*.34),0,'#fff',0)}</g>`+el(0,cy,rx,ry,'none',7)}
function sourcils(o,c,w=13){const h=(o.sour||0)*20,a=(o.ang||0)*18;return pa(`M-92 ${-88-h-a}Q-60 ${-106-h} -28 ${-88-h+a}`,'none',w,c)+pa(`M92 ${-88-h-a}Q60 ${-106-h} 28 ${-88-h+a}`,'none',w,c)}
const visage=(o,s,nez)=>oeil(-54,-14,o,s)+oeil(54,-14,o,s)+nez+bouche(62,o)+(o.rouge?el(-96,48,24,15,'#ff7f8f',0,'opacity=".55"')+el(96,48,24,15,'#ff7f8f',0,'opacity=".55"'):'')+
 (o.goutte?pa(`M118 ${-90+(o.t*60%50)}q20 32 0 44q-20-12 0-44Z`,'#8fdcff',5):'');
function teteNino(o){const S='#f0b48a';return el(-148,4,26,34,S)+el(148,4,26,34,S)+pa('M-140-20C-145-150 145-150 140-20C150 90 80 140 0 140S-150 90-140-20Z',S)+
 pa('M-150-22C-176-84-150-128-172-170C-130-164-112-190-104-222C-66-186-44-200-16-240C2-200 34-194 76-222C78-186 112-172 160-184C138-140 168-98 148-22C138-58 128-76 112-92C96-70 84-66 66-98C44-72 20-72 4-102C-20-70-46-72-62-100C-84-72-104-66-118-88C-136-70-142-48-150-22Z','#3a2440')+
 pa('M-98-176Q-70-166-44-186M20-190Q52-176 84-188','none',6,'#6b4a78')+visage(o,S,pa('M-8 22q10 16 20 2','none',7))+sourcils(o,'#3a2440')}
function teteMaman(o){const S='#eeb092',H='#a8432f',bi=(x,y,r)=>g(`translate(${x} ${y}) rotate(${r})`,re(-44,-27,88,54,20,'#ff9ccc')+pa('M-22-26V26M0-26V26M22-26V26','none',5,'#d65a9a'));
 return pa('M-168 30C-200-130-110-210 0-212S200-130 168 30C160 110-160 110-168 30Z',H)+pa('M-134-20C-140-140 140-140 134-20C144 90 76 138 0 138S-144 90-134-20Z',S)+pa('M-140-10C-136-120-60-130 10-112C70-100 128-92 140-10C170-110 90-178 0-176S-170-110-140-10Z',H)+
 bi(0,-212,0)+bi(-98,-182,-28)+bi(98,-182,28)+bi(-160,-106,-64)+bi(160,-106,64)+visage(o,S,pa('M-4 16q16 10 2 20','none',7))+
 pa('M-94-44l-20-14M94-44l20-14M-98-26l-22-6M98-26l22-6','none',7)+sourcils(o,'#7d2c1e',11)}
function tetePapa(o){const S='#f2b690';return el(-146,10,28,36,S)+el(146,10,28,36,S)+pa('M-138-20C-140-160 140-160 138-20C150 96 84 146 0 146S-150 96-138-20Z',S)+pa('M-142-6C-166-50-150-80-126-92C-122-60-130-40-142-6ZM142-6C166-50 150-80 126-92C122-60 130-40 142-6Z','#5a4536')+
 pa('M-20-132Q-6-160 10-134M6-134Q20-158 30-128','none',6,'#5a4536')+oeil(-54,-14,o,S)+oeil(54,-14,o,S)+bouche(88,o)+el(0,26,32,25,'#ee9a78')+pa('M0 52C-30 30-90 40-112 78C-70 74-40 92 0 74C40 92 70 74 112 78C90 40 30 30 0 52Z','#5a4536')+
 (o.yaourt?pa('M-70 62q20-14 40 4q18 14 34 0q20 20 44 0q16-6 30 6q-4 22-26 16q-20 22-42 8q-26 18-46 2q-28 4-34-36Z','#fffdf3',5):'')+sourcils(o,'#5a4536',16)}
function nino(o){const c='#22b3a6',b=o.bob||0,f=o.pieds||[-52,0,52,0],hy=-340+b,S='#f0b48a';
 const main=(x,y)=>el(x,y,27,26,S);const G=o.g||[-130,-250],R=o.d||[130,-250];
 return g(`rotate(${o.pen||0})`,membre(-40,hy+150,f[0],f[1]-26,46,c)+membre(40,hy+150,f[2],f[3]-26,46,c)+[[f[0],f[1]],[f[2],f[3]]].map(([x,y])=>el(x+10,y-16,48,24,'#ffcf4a')).join('')+
 (o.dg?membre(-72,hy-10,G[0],G[1]+b,40,c,o.pg??24)+main(...G):'')+
 pa(`M-82 ${hy-30}C-96 ${hy+60}-98 ${hy+130}-88 ${hy+178}Q0 ${hy+200} 88 ${hy+178}C98 ${hy+130} 96 ${hy+60} 82 ${hy-30}Q0 ${hy-62}-82 ${hy-30}Z`,c)+
 [[-44,40],[36,20],[-10,110],[52,120],[-58,140]].map(([x,y])=>`<path transform="translate(${x} ${hy+y}) scale(.62)" d="M0-22L6-7 22-6 10 5 14 21 0 12-14 21-10 5-22-6-6-7Z" fill="#ffe27a"/>`).join('')+
 g(`translate(${o.tx||0} ${hy-158+(o.ty||0)}) rotate(${o.tr||0})`,teteNino(o))+
 (o.dg?'':membre(-72,hy-10,G[0],G[1]+b,40,c,o.pg??24)+main(G[0],G[1]+b))+membre(72,hy-10,R[0],R[1]+b,40,c,o.pd??-24)+(o.tient?g(`translate(${R[0]} ${R[1]+b-34})`,o.tient):'')+main(R[0],R[1]+b))}
function maman(o){const c='#e0559a',b=o.bob||0,hy=-400+b,S='#eeb092',G=o.g||[60,-310],R=o.d||[-60,-280];
 return g(`rotate(${o.pen||0})`,el(-52,-16,52,26,'#ffd3ea')+el(52,-16,52,26,'#ffd3ea')+
 pa(`M-88 ${hy-20}C-120 ${hy+120}-140 ${hy+300}-136 -44Q0 -14 136 -44C140 ${hy+300} 120 ${hy+120} 88 ${hy-20}Q0 ${hy-54}-88 ${hy-20}Z`,c)+pa(`M-46 ${hy-34}L10 ${hy+90}L4 -34M52 ${hy-34}L10 ${hy+90}`,'none',7)+re(-108,hy+128,216,34,10,'#b53a78')+re(40,hy+200,66,70,12,'#ec77b2',6)+
 g(`translate(${o.tx||0} ${hy-150+(o.ty||0)}) rotate(${o.tr||0})`,teteMaman(o))+
 membre(-84,hy,G[0],G[1]+b,46,c,o.pg??40)+el(G[0],G[1]+b,28,27,S)+membre(84,hy,R[0],R[1]+b,46,c,o.pd??-40)+(o.tient?g(`translate(${R[0]} ${R[1]+b-30})`,o.tient):'')+el(R[0],R[1]+b,28,27,S))}
const yaourt=(o={})=>pa('M-44-50H44L34 50H-34Z','#fff')+pa('M-41-22H41L36 26H-36Z','#ffd84d',5)+`<text y="12" text-anchor="middle" font-family="Titre" font-size="30" fill="${INK}">VANILLE</text>`+(o.ouvert?el(0,-50,44,11,'#d9e2ef',6):pa('M-50-50Q0-66 50-50Q0-38-50-50Z','#ff6f61',6));
const cuillere=pa('M0 60V-10','none',20)+pa('M0 60V-10','none',9,'#dfe6f2')+el(0,-34,20,30,'#dfe6f2',6);
