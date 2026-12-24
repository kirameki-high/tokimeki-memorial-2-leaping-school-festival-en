#!/bin/zsh
# jump.sh FRAMES SEED SCENE...   jump to each scene from state t3name (name entry, before the first scene loads) and auto-play it; log and pictures go to shown3/play
cd "${0:A:h}/.."; F=$1; S=$2; shift 2
for n in "$@"; do h=$(printf '%s\0\0\0\0\0\0\0\0' "$n" | head -c 8 | xxd -p)
 ./emu/run.sh "${B:-LSF test3/LSF test3.m3u}" load="$PWD/emu/states/${ST:-t3jump}" hex=8007236c:$h mash=circle:8:6:40 tap=triangle:6:120 tap=circle:6:300 auto=$F:$S:${IDLE:-3000}:"$PWD/${D:-shown3/play}/$n":${EV:-12} > "${D:-shown3/play}/$n.log" 2>&1
 echo "$n $(tail -1 ${D:-shown3/play}/$n.log | cut -c1-150)"; done
