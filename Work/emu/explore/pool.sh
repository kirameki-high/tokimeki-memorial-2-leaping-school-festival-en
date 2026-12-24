#!/bin/zsh
# pool.sh FRAMES SEED JOBS   explore the scenes in emu/explore/todo.txt, JOBS at a time. Can be stopped and started again: finished scenes are in shown4/ex2/done.SEED
cd "${0:A:h}/../.."; mkdir -p shown4/ex2; K=shown4/ex2/done.$2; touch $K
grep -vxFf $K emu/explore/todo.txt | xargs -P $3 -I{} zsh -c "./emu/explore/ex.sh {} $1 $2 >> shown4/ex2/sum.$2 2>&1 && echo {} >> $K"
echo finished seed $2 >> shown4/ex2/sum.$2
