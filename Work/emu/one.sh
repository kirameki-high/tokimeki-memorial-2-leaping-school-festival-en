#!/bin/zsh
# one.sh full|mei SEED   one whole playthrough from a new game (full) or from Mei's first arcade game (mei); log and pictures in shown3/fullSEED or shown3/meiSEED
cd "${0:A:h}/.."; d=shown3/$1$2; mkdir -p $d
if [ $1 = full ]; then D=$d EV=40 IDLE=6000 ./emu/jump.sh 200000 $2 sStart
else ./emu/run.sh "${B:-LSF test3/LSF test3.m3u}" load="$PWD/emu/states/t3mei" auto=200000:$2:6000:"$PWD/$d/sStart":40 > $d/sStart.log 2>&1; tail -1 $d/sStart.log; fi
