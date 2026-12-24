#!/bin/zsh
# pass6.sh JOBS   all scenes on the newest build with the nickname on and every frame logged (emu/psx_lsf4). Finished scenes in shown4/ex6/done.6; start again to resume
cd "${0:A:h}/../.."; export OUT=shown4/ex6 PSX=psx_lsf4; mkdir -p $OUT; touch $OUT/done.6
one() { n=$1; case ${(U)n} in SHK1103) v=3;; SAK*) v=5;; SHK*|SKO*) v=2;; SHM1*) v=7;; SHMHW) v=6;; SMEHW) v=4;; SKD*) v=9;; SKR*) v=8;; SMA*) v=11;; SME1*) v=10;; SMI*) v=6;; SMY*) v=4;; *) v=5;; esac
 NICK=$v ./emu/explore/ex.sh $n 60000 6 >> $OUT/sum.6 2>&1 && echo $n >> $OUT/done.6; }
[[ -n $SCENE ]] && { one $SCENE; exit; }
grep -vxFf $OUT/done.6 emu/explore/todo.txt | xargs -P $1 -I{} env SCENE={} ./emu/explore/pass6.sh 1
echo finished >> $OUT/sum.6
