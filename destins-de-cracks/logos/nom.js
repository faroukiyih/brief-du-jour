// node nom.js : 3 logos avec le nom de la chaîne + planche
const {chromium}=require('playwright'),fs=require('fs');
const K='#0d0d12',O='#ffc928',F='data:font/ttf;base64,'+fs.readFileSync(__dirname+'/../../fonts/titre.ttf').toString('base64');
const roi=fs.readFileSync(__dirname+'/logos.js','utf8');const bloc=roi.slice(roi.indexOf("const K="),roi.indexOf("const renard=")).replace(/^const K=.*$/m,"const K='#0d0d12';");
const {R,ray}=new Function(bloc+';return {R:roi,ray}')();
const t=(s,x,y,z,c,l,o='')=>`<text x="${x}" y="${y}" text-anchor="middle" font-family="T" font-size="${z}" fill="${c}" ${l?`textLength="${l}" lengthAdjust="spacingAndGlyphs"`:''} ${o}>${s}</text>`;
const pent=(x,y,r,a,f=K)=>{let d='';for(let i=0;i<5;i++){const u=a+i*1.2566;d+=(i?'L':'M')+(x+r*Math.cos(u))+' '+(y+r*Math.sin(u))}return `<path d="${d}Z" fill="${f}"/>`};
const ballon=(x,y,r,i)=>{let s=`<clipPath id="b${i}"><circle cx="${x}" cy="${y}" r="${r}"/></clipPath><circle cx="${x}" cy="${y}" r="${r}" fill="#fff"/><g clip-path="url(#b${i})">${pent(x,y,r*.36,-1.5708)}`;for(let k=0;k<5;k++){const a=-1.5708+k*1.2566,c=Math.cos(a),n=Math.sin(a);s+=`<path d="M${x+c*r*.34} ${y+n*r*.34}L${x+c*r*.7} ${y+n*r*.7}" stroke="${K}" stroke-width="${r*.06}"/>`+pent(x+c*r*1.02,y+n*r*1.02,r*.36,a+3.1416)}return s+`</g><circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="#fff" stroke-width="${r*.1}"/>`};
// A : CRACKS fendu par un éclair, moitié blanche, moitié or
const ec='M640 290L548 492L622 508L520 760';
const A=`<rect width="1000" height="1000" fill="#c8102e"/><clipPath id="g"><path d="${ec}L0 1000L0 0L640 0Z"/></clipPath><clipPath id="d"><path d="${ec}L1000 1000L1000 0L640 0Z"/></clipPath>`+t('DESTINS DE',500,300,150,'#fff',480)+
`<g clip-path="url(#g)"><g transform="translate(-9 9)">${t('CRACKS',500,680,400,'#fff',800)}</g></g><g clip-path="url(#d)"><g transform="translate(9 -9)">${t('CRACKS',500,680,400,'#ffd23f',800)}</g></g><path d="M640 290L548 492L622 508L520 760" fill="none" stroke="#c8102e" stroke-width="24" stroke-linejoin="miter"/>`+ballon(500,812,72,1);
// B : blason de club
const sh='M500 70L850 165V520Q850 790 500 940Q150 790 150 520V165Z';
const B=`<rect width="1000" height="1000" fill="#0b5d3b"/><path d="${sh}" fill="${O}" stroke="${K}" stroke-width="14"/><g transform="translate(500 500) scale(.92) translate(-500 -500)"><clipPath id="s"><path d="${sh}"/></clipPath><path d="${sh}" fill="${K}"/><g clip-path="url(#s)"><rect x="100" y="395" width="800" height="250" fill="${O}"/></g></g>`+t('DESTINS DE',500,355,150,'#fff',500)+t('CRACKS',500,628,262,K,590)+ballon(500,755,88,2)+[-80,0,80].map(x=>`<path transform="translate(${500+x} ${x?182:168}) scale(${x?1.2:1.6})" d="M0-22L6-7 22-6 10 5 14 21 0 12-14 21-10 5-22-6-6-7Z" fill="${O}"/>`).join('');
// C : le crack couronné + le nom en bandeau
const C=ray('#d92b3a','#c11f2e')+`<g transform="translate(500 690) scale(.72) translate(-500 -800)">${R()}</g><path d="M0 590H1000V1000H0Z" fill="${K}"/><path d="M0 590H1000" stroke="${O}" stroke-width="16"/>`+t('DESTINS DE',500,690,104,'#fff',360)+t('CRACKS',500,880,232,O,560);
const L={'A-blason':B,'B-roi-et-nom':C};
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:1000,height:1000}});
for(const [n,s] of Object.entries(L)){await pg.setContent(`<style>@font-face{font-family:T;src:url(${F})}body{margin:0}</style><svg width="1000" height="1000" style="display:block">${s}</svg>`);await pg.evaluate(()=>document.fonts.load('20px T'));await pg.screenshot({path:`${__dirname}/nom-${n}.png`})}
const im=Object.keys(L).map(n=>'data:image/png;base64,'+fs.readFileSync(`${__dirname}/nom-${n}.png`).toString('base64'));
await pg.setViewportSize({width:900,height:1040});await pg.setContent(`<body style="margin:0;background:#0f0f0f;color:#fff;font:700 54px sans-serif">${im.map((s,i)=>`<div style="display:flex;align-items:center;justify-content:center;gap:50px;height:520px"><span>${'ABC'[i]}</span><img src="${s}" style="width:470px;border-radius:50%"><img src="${s}" style="width:110px;border-radius:50%"></div>`).join('')}</body>`);await pg.screenshot({path:__dirname+'/planche-nom.png'});await b.close()})()
