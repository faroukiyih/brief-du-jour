# tout.sh DOSSIER_TRAVAIL REPO : segments, Short, puis 10 h (voiture.wav deja fait par son.py)
set -e; cd $1; PY=ven/bin/python; A=$2/pluie/voiture; mkdir -p vo/seg
$PY $A/anime.py $A/scene.png vo/seg/V V f1; $PY $A/anime.py $A/scene.png vo/seg/L L c,f1,f2,f3
cd vo; cp ../voiture.wav pluie.wav; cp ../voiture.wav.json pluie.wav.json; python3 $2/pluie/assemble.py
../$PY - $2 <<'P'
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda n,s:ImageFont.truetype(f'{sys.argv[1]}/fonts/{n}.ttf',s)
def t(L,out,y=1330):
    o=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(o)
    for s,f,z,c in L:d.text((500,y),s,font=F(f,z),fill=c,anchor='mm');y+=int(z*1.25)
    m=Image.new('RGBA',o.size,(0,0,0,0));m.putalpha(o.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v:min(255,int(v*1.8))));m.alpha_composite(o);m.save(out)
t([("Il pleut. Tu es au chaud.",'bold',72,(255,255,255,255)),("Ferme les yeux…",'semi',56,(255,214,150,255))],'t1.png')
t([("10 heures complètes",'bold',72,(255,255,255,255)),("sur It's Time To Sleep",'semi',56,(255,214,150,255))],'t2.png')
P
ffmpeg -v error -y -stream_loop 1 -i seg/V-f1.mp4 -ss 280 -t 24 -i pluie.wav -loop 1 -t 24 -i t1.png -loop 1 -t 24 -i t2.png -filter_complex "[2]fade=in:st=0:d=0.1:alpha=1,fade=out:st=6:d=0.8:alpha=1[a];[3]fade=in:st=17:d=0.8:alpha=1[b];[0][a]overlay[x];[x][b]overlay,trim=0:24,format=yuv420p[v];[1]loudnorm=I=-17:TP=-2,aresample=44100,afade=in:d=0.3,afade=out:st=23:d=1[s]" -map '[v]' -map '[s]' -t 24 -r 30 -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 192k -movflags +faststart court.mp4
ffmpeg -v error -y -i pluie.wav -c:a aac -b:a 160k boucle.m4a &
ffmpeg -v error -y -stream_loop 29 -i pluie.wav -t 36000 -af afade=in:d=4,afade=out:st=35985:d=15 -c:a aac -b:a 160k son10h.m4a; wait
ffmpeg -v error -y -f concat -safe 0 -i liste.txt -i son10h.m4a -map 0:v -map 1:a -c copy -t 36000 -movflags +faststart long.mp4; rm -f son10h.m4a boucle.m4a; echo FINI; ls -la
