#!/bin/zsh
# bg.sh OUT STATE(a v0.6.2 state at the end of name entry) NAME...  shows each background in the game: scene sAk1029 with the name of its station picture swapped
cd "${0:A:h}/../.."; O=$1; S=$2; shift 2; h=$(printf 'sAk1029\0' | xxd -p); A=800a0068; a=()
for n in "$@"; do x=$(printf '%s\0' "$n" | xxd -p); a+=(load=$S hex=8007236c:$h tap=circle:4:1); for i in {1..24}; do a+=(run=10 hex=$A:$x); done; a+=(run=250 tap=circle:4:200 tap=circle:4:250 shot=$O/$n.png); done
PSX=psx_lsf4 perl -e 'alarm 100; exec @ARGV' ./emu/run.sh "LSF v0.6.2/LSF v0.6.2.m3u" $a > $O/${1}.log 2>&1
