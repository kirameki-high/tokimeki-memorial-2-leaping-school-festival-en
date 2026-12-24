#!/bin/zsh
# tour.sh OUT TAPS SCENE...   jump to scenes in v0.6.0 and take a picture after every 4 presses of circle (to look at signs and pictures)
cd "${0:A:h}/.."; O=$1; N=$2; shift 2; mkdir -p $O
for n in "$@"; do h=$(printf '%s\0\0\0\0\0\0\0\0' "$n" | head -c 8 | xxd -p)
 case $n in *1103*|*end) G=emu/d27/d2.m3u; J=t6end;; *) G="LSF v0.6.2/LSF v0.6.2.m3u"; J=t6jump;; esac
 a=(); for i in {1..$N}; do a+=(mash=circle:4:6:40 "shot=$PWD/$O/${n}_$(printf %03d $i).png"); done
 ./emu/run.sh "$G" load="$PWD/emu/states/$J" hex=8007236c:$h mash=circle:8:6:40 tap=triangle:6:120 tap=circle:6:300 $a > $O/$n.log 2>&1; echo $n done; done
