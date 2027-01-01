#!/bin/bash
# bash voix.sh DOSSIER : lignes.txt (clé|personnage|texte) -> v/clé.mp3
cd "$(dirname "$0")/$1"; export SSL_CERT_FILE=/root/.ccr/ca-bundle.crt; mkdir -p v
while IFS='|' read -r k q t; do [ -s v/$k.mp3 ] && continue
case $q in nino) V=fr-FR-RemyMultilingualNeural; R=+12%; H=+28Hz;; maman) V=fr-FR-DeniseNeural; R=+4%; H=-4Hz;; papa) V=fr-FR-HenriNeural; R=-8%; H=-22Hz;; esac
(for i in 1 2 3; do /tmp/brief-venv/bin/edge-tts ${HTTPS_PROXY:+--proxy "$HTTPS_PROXY"} --voice $V --rate=$R --pitch=$H --text "$t" --write-media v/$k.mp3 >/dev/null 2>&1 && break; sleep 2; done) &
done < lignes.txt; wait
