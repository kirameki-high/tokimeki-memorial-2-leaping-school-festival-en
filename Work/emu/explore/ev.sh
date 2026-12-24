#!/bin/zsh
# ev.sh OUT STATE(end of name entry) NAME...  shows animated story pictures (e_me01501, e_hm028a01...) in the game: scene sHm1024 with the name of its first picture swapped
cd "${0:A:h}/../.."; O=$1; S=$2; shift 2; export PSX=psx_lsf4; D="LSF v0.6.3/LSF v0.6.3.m3u"
a=(load=$S hex=8007236c:$(printf 'sHm1024\0' | xxd -p) tap=circle:4:400); for i in {1..21}; do a+=(tap=circle:4:60); done; ./emu/run.sh $D $a save=$O/st_pre > $O/pre.log 2>&1
for n in "$@"; do b=(load=$O/st_pre hex=800a05ec:$(printf "$n\\0" | xxd -p)); for i in {1..6}; do b+=(tap=circle:4:120); [ $i -gt 3 ] && b+=(shot=$O/${n}_$i.png); done; perl -e 'alarm 60; exec @ARGV' ./emu/run.sh $D $b > $O/$n.log 2>&1; done
