# Le Brief du Jour : fabriquer le Short quotidien

Chaîne : https://www.youtube.com/@lebriefdujourfr (id UCSqPzJEa5xvM0r04OjYBELQ). Aucun mot de passe ni clé dans ce dossier.

1. Regarder les Shorts de la chaîne : si le brief du jour y est déjà, s'arrêter.
2. Choisir 3 infos dans https://www.franceinfo.fr/archives/AAAA/JJ-mois-AAAA.html et OUVRIR chaque article. Seulement des faits confirmés, affirmations attribuées, politique neutre, jamais le nom d'une victime privée ni d'un mineur. Tenir les promesses du brief précédent.
3. `AAAA-MM-JJ/voix.txt`, environ 100 mots : l'info la plus forte, dite dès la première phrase (pas de bonjour) ; « Voici ton brief du <date>. » ; « Un. … Deux. … Trois. … » ; « Abonne-toi pour ton brief de demain. »
4. `bash voix.sh AAAA-MM-JJ`, puis écrire `nombres.txt` (lettres=chiffres, une ligne par nombre) et lancer `python3 soustitres.py AAAA-MM-JJ 130` (74 pour la vidéo longue) : crée sous-titres.srt.
5. 5 ou 6 photos Wikimedia Commons dans images/ : `<nom>.jpg` et `<nom>.credit` (« Auteur — Licence — Wikimedia Commons »). Trouver les fichiers par recherche web sur commons.wikimedia.org, lire la licence sur la page du fichier, télécharger la vignette 1280px sur upload.wikimedia.org/wikipedia/commons/thumb/, une par une, une toutes les 25 s (Commons renvoie 429 sinon ; chercher les photos dès le début), en respectant Retry-After. Regarder chaque image. « Image d'illustration » ou « Photo d'archive » si ce n'est pas la scène réelle.
   Si Commons bloque : `node dessins/dessins.js DOSSIER_SORTIE` dessine des visuels libres (format long et court) ; en ajouter dans ce fichier plutôt que d'attendre. Crédit : « Illustration : Le Brief du Jour ».
6. `config.json` sur le modèle de 2027-01-01 (temps pris dans voix.srt). Toujours remplir `une` : le sujet principal en 30 caractères au plus (bandeau rouge visible pendant tout le Short, car YouTube choisit lui-même l'image de la grille ; « À LA UNE : » est ajouté tout seul). Le bandeau cache le haut de l'image jusqu'à 338 px : garder le sujet plus bas.
7. `/tmp/brief-venv/bin/python rendu.py AAAA-MM-JJ 3 12 20 30 42` crée apercu.jpg : le regarder. Puis la même commande sans les temps pour la vidéo.
8. Contrôler : 1080x1920, 35 à 60 s, environ -14 LUFS. Rouvrir les articles juste avant de publier, car les bilans changent.
9. Titre de 100 caractères maximum finissant par #shorts. Description : 3 infos, sources, crédits photos, « Voix de synthèse. », hashtags.

# Heure de publication

Depuis le 1er janvier 2027 : lancement à 17 h 41, en ligne vers 18 h (Paris). Les Shorts sortis entre 17 h et 20 h 30 faisaient 1 300 à 1 500 vues, ceux de 10 h 100 à 230. Test d'une semaine : comparer les vues le 8 janvier.

# Vidéo longue du jour (demandée tous les jours)

- Dossier `AAAA-MM-JJ-sujet/`, 2 à 4 min, 330 à 550 mots, sur l'info la plus forte du Short. Plan : accroche et question ; ce qui s'est passé ; contexte et dates ; réactions et points contestés ; « Et maintenant ? » avec ce qu'on ne sait pas ; date des informations ; appel à l'abonnement.
- `bash voix.sh DOSSIER +4%`, sous-titres.srt (2 lignes au plus : couper les blocs trop longs), 8 à 15 photos, `config.json` (format en tête de rendu_long.py), aperçu, puis `rendu_long.py DOSSIER`. La miniature est créée en même temps : la regarder.
- Description : résumé, chapitres à partir de 00:00, sources, crédits, « Voix de synthèse. ».

# Publication (Zapier, application YouTube)

1. Les scripts, textes et config vont sur `main`. Les .mp4 et la miniature vont SEULEMENT sur la branche `videos`, remplacée chaque jour (un seul commit, push forcé sur cette branche uniquement) pour que le dépôt reste léger. Fichiers de moins de 100 Mo.
2. Lien donné à Zapier : https://raw.githubusercontent.com/faroukiyih/brief-du-jour/<commit de videos>/<fichier>. Vérifier qu'il répond 200 avec la bonne taille.
3. Vérifier que la connexion Zapier est celle de la chaîne UCSqPzJEa5xvM0r04OjYBELQ (Le Brief du Jour). L'autre connexion est la chaîne sommeil : ne jamais y publier le Brief.
4. `upload_video` : la longue d'abord (avec `thumbnail`), puis le Short, dont la description commence par « ▶ La vidéo complète : https://youtu.be/<id> ». privacy_status public, category_id 25, made_for_kids false, langues fr.
   Le Short part aussi avec `thumbnail` : sa première image (titre visible), en couverture.jpg 1080x1920.
5. Pour chacune, PUT https://www.googleapis.com/youtube/v3/videos?part=status avec containsSyntheticMedia true, en gardant privacyStatus public et selfDeclaredMadeForKids false.
6. En cas d'erreur ou de doute, regarder la chaîne avant de renvoyer : jamais deux envois de la même vidéo.
7. Économiser les appels Zapier : 4 par jour au plus.
