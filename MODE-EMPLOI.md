# Le Brief du Jour : fabriquer le Short quotidien

Chaîne : https://www.youtube.com/@lebriefdujourfr (id UCSqPzJEa5xvM0r04OjYBELQ). Aucun mot de passe ni clé dans ce dossier.

1. Regarder les Shorts de la chaîne : si le brief du jour y est déjà, s'arrêter.
2. Choisir 3 infos dans https://www.franceinfo.fr/archives/AAAA/JJ-mois-AAAA.html et OUVRIR chaque article. Seulement des faits confirmés, affirmations attribuées, politique neutre, jamais le nom d'une victime privée ni d'un mineur. Tenir les promesses du brief précédent.
3. `AAAA-MM-JJ/voix.txt`, environ 100 mots : l'info la plus forte ; « Voici ton brief du <date>. » ; « Un. … Deux. … Trois. … » ; « Abonne-toi pour ton brief de demain. »
4. `bash voix.sh AAAA-MM-JJ`, puis copier voix.srt en sous-titres.srt avec les nombres en chiffres et des espaces insécables dans « … » et avant %.
5. 5 ou 6 photos Wikimedia Commons dans images/ : `<nom>.jpg` et `<nom>.credit` (« Auteur — Licence — Wikimedia Commons »). Trouver les fichiers par recherche web sur commons.wikimedia.org, lire la licence sur la page du fichier, télécharger la vignette 1280px sur upload.wikimedia.org/wikipedia/commons/thumb/, une par une, en respectant Retry-After. Regarder chaque image. « Image d'illustration » ou « Photo d'archive » si ce n'est pas la scène réelle.
6. `config.json` sur le modèle de 2026-12-29 (temps pris dans voix.srt).
7. `/tmp/brief-venv/bin/python rendu.py AAAA-MM-JJ 3 12 20 30 42` crée apercu.jpg : le regarder. Puis la même commande sans les temps pour la vidéo.
8. Contrôler : 1080x1920, 35 à 60 s, environ -14 LUFS. Rouvrir les articles juste avant de publier, car les bilans changent.
9. Titre de 100 caractères maximum finissant par #shorts. Description : 3 infos, sources, crédits photos, « Voix de synthèse. », hashtags.
