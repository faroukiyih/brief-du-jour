// node rendu.js DOSSIER [t1 t2 ...] : sans temps = vidéo complète ; avec temps = apercu.png
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const D=path.resolve(__dirname,process.argv[2]),F=path.join(__dirname,'../fonts'),ts=process.argv.slice(3).map(Number),N=4;
const b64=p=>'data:font/ttf;base64,'+fs.readFileSync(p).toString('base64');
const T=JSON.parse(fs.readFileSync(D+'/temps.json'));
const IM={};const ph=D+'/photos/';if(fs.existsSync(ph))for(const n of fs.readdirSync(ph).filter(n=>/\.(jpg|png)$/.test(n))){const k=n.replace(/\.\w+$/,'');IM[k]={src:'data:image/'+(n.endsWith('png')?'png':'jpeg')+';base64,'+fs.readFileSync(ph+n).toString('base64'),credit:fs.readFileSync(ph+k+'.credit','utf8').trim()}}
const html=`<style>@font-face{font-family:Titre;src:url(${b64(F+'/titre.ttf')})}@font-face{font-family:Gras;src:url(${b64(F+'/bold.ttf')})}@font-face{font-family:Main;src:url(${b64(F+'/semi.ttf')})}body{margin:0}</style><svg id="s" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" style="display:block;isolation:isolate"></svg><script>window.IMG=${JSON.stringify(IM)};window.TEMPS=${JSON.stringify(T)}</script><script>${fs.readFileSync(__dirname+'/persos.js')}</script><script>${fs.readFileSync(D+'/scene.js')}</script>`;
(async()=>{const b=await chromium.launch(),out=D+'/images';fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out);
const fr=ts.length?ts.map(t=>Math.round(t*T.fps)):[...Array(T.nf).keys()];
await Promise.all([...Array(N).keys()].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.setContent(html);await p.evaluate(()=>Promise.all([...[...document.fonts].map(f=>f.load()),...[...document.images].map(i=>i.decode())]));
for(let i=w;i<fr.length;i+=N){await p.evaluate(f=>image(f),fr[i]);await p.screenshot({path:`${out}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:ts.length?80:93})}}));await b.close();
if(ts.length)execFileSync('ffmpeg',['-v','error','-y','-i',out+'/%05d.jpg','-vf',`scale=360:-1,tile=${Math.min(8,ts.length)}x${Math.ceil(ts.length/8)}`,'-frames:v','1',D+'/apercu.jpg']);
else execFileSync('ffmpeg',['-v','error','-y','-framerate',''+T.fps,'-i',out+'/%05d.jpg','-i',D+'/audio.wav','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',D+'/episode.mp4']);
fs.rmSync(out,{recursive:true})})();
