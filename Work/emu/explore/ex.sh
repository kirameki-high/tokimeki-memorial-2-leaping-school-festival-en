#!/bin/zsh
# ex.sh SCENE FRAMES SEED   explore one scene: every choice, random story flags. Result: shown4/ex/SCENE_SEED.txt and pictures
cd "${0:A:h}/../.."; n=$1; o=${OUT:-shown4/ex2}; mkdir -p $o; T=$(mktemp -d)
case $n in *1103*|*end) G=emu/d27/d2.m3u; J=t6end;; *) G="LSF v0.6.2/LSF v0.6.2.m3u"; J=t6jump;; esac
h=$(printf '%s\0\0\0\0\0\0\0\0' $n | head -c 8 | xxd -p)
./emu/run.sh $G load=emu/states/$J hex=8007236c:$h save=$T/base >/dev/null
f=${FF:-emu/explore/flags/${(U)n}.txt}; [ -f $f ] || f=/dev/null
./emu/run.sh $G explore=$2:$3:9000:"$PWD/$o/${n}_$3":8007236c:"$PWD/$f":$T/base | grep -v '^shot'
rm -rf $T
