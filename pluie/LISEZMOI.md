# Vidéos de pluie (It's Time To Sleep, chaîne UCxEzdGhKAW6rV1RYsUFpDFA)

1. Environnement : `uv venv -p 3.11 ven`, puis bpy==4.5.18 numpy==1.26.4 scipy pillow.
2. `cabane.py L H ECHANTILLONS SORTIE.png nuit|eclair` : décor 3D (Blender Cycles), environ 5 min par image.
3. `son.py 1200 pluie.wav GRAINE` : 20 min en boucle. Base : `reel/Rain_(1).ogg` (ezwa, PDSounds, domaine public, Wikimedia Commons), à convertir en `reel/pluie.wav` (44,1 kHz mono). Le .json donne les segments avec tonnerre.
4. `pluie.py NUIT.png ECLAIR.png seg/L L c,f1,f2,f3` : segments de 20 s en boucle, éclair à 5 s.
5. `assemble.py` écrit `liste.txt`, puis ffmpeg concat en copie + audio de 10 h (stream_loop 29, fondus).
6. Short : `court.py` (textes), 26 s. Miniature : la scène sans texte.
7. Envoi : Zapier, requête POST `upload/youtube/v3/videos?uploadType=resumable` sur la connexion de la chaîne sommeil, qui renvoie un lien ; puis `envoi.py FICHIER LIEN sortie.json`. Ne jamais publier ce lien. La miniature passe de la même façon par `thumbnails/set`. `publishAt` + privé = sortie programmée.

Changer de décor et de bruit de pluie à chaque vidéo.

## Dormeur de lumière « 432 Hz » (cosmos/)
Corps MakeHuman (CC0 : base.obj, rig et cibles sur GitHub), cerveau fsaverage5 (fourni avec nilearn). `corps.py corps|cerveau|drap L H SPP NOM`, puis `anim.py NOM L H sortie.mp4` (boucle de 30 s), `son.py` (boucle de 16 min accordée à 432 Hz). Concat de 360 boucles pour 3 h. Short vertical : respiration guidée (le cerveau s'éclaire à l'inspiration, cycle de 10 s). Ne jamais promettre de guérison.

## Dormeuse en voiture (voiture/)
`image.py` (RealVisXL V5.0) -> `scene.png` ; `son.py 1200 voiture.wav GRAINE` (depuis le dossier qui contient reel/) ; `anime.py` (vitre, respiration, éclairs) ; `tout.sh` enchaîne segments, Short et 10 h.
