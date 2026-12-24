#!/bin/zsh
# pool.sh FRAMES SEED JOBS [FOLDER]   play every scene in emu/scenes.txt, JOBS at a time; skips scenes already done for this seed, so it can be stopped and restarted
cd "${0:A:h}/.."; F=$1; S=$2; J=$3; export D=${4:-shown3/play}; mkdir -p $D; K=$D/done.$S; touch $K
grep -vxFf $K emu/scenes.txt | xargs -P $J -I{} zsh -c "./emu/jump.sh $F $S {} >> $D/sum.$S && echo {} >> $K"
echo finished seed $S
