#!/bin/bash
# bash voix.sh DOSSIER [+6%] : voix.txt -> voix.mp3 + voix.srt (+6% Short, +4% longue)
set -e; K=$(cd "$(dirname "$0")"; pwd); V=/tmp/brief-venv
[ -x $V/bin/edge-tts ] || { python3 -m venv $V; $V/bin/pip -q install edge-tts pillow; }
[ -f /root/.ccr/ca-bundle.crt ] && export SSL_CERT_FILE=/root/.ccr/ca-bundle.crt
cd "$K/$1"; $V/bin/edge-tts ${HTTPS_PROXY:+--proxy "$HTTPS_PROXY"} -v fr-FR-VivienneMultilingualNeural --rate=${2:-+6%} -f voix.txt --write-media voix.mp3 --write-subtitles voix.srt
ffprobe -v error -show_entries format=duration -of csv=p=0 voix.mp3
