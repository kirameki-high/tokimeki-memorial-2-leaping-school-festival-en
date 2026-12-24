#!/bin/zsh
# make_patches.sh "BUILD FOLDER in Work" VERSION [OUTPUT FOLDER]
# writes Patches/VERSION/: disc 1, disc 2, and a small disc 2 patch that leaves the four credits movies in Japanese. Proves each patch.
set -e
export PATH=/opt/homebrew/bin:$PATH
cd "${0:A:h}/../.."; S="Work/$1"; V="$2"; P="${3:-Patches/$V}"; T=$(mktemp -d); trap 'rm -rf $T' EXIT
O=("Japanese/LSF Disc 1.bin" "Japanese/LSF Disc 2.bin"); want=(9bdd627a9b705f508806007bbdfd4da9 4d1a5153fec8021b5f6ec6cdc08519f7)
[ -e "$P" ] && { echo "$P is already there"; exit 1 }
for d in 1 2; do [[ $(md5 -q "$O[$d]") = $want[$d] ]] || { echo "original disc $d is not as expected"; exit 1 }; done
mkdir -p "$P"
one() { # original english patch     (-A= keeps this Mac's file names out of the patch)
  local out=$T/${3:t}.out
  xdelta3 -e -9 -S djw -B 134217728 -A= -f -s "$1" "$2" "$3" && xdelta3 -d -f -s "$1" "$3" $out && cmp $out "$2" &&
  echo "ok  ${3:t}  $(stat -f %z "$3") bytes  result md5 $(md5 -q $out)" || { echo "FAILED $3"; return 1 }
  rm -f $out
}
cp -c "$S/LSF2.bin" $T/s2.bin; chmod u+w $T/s2.bin; k=0
python3 handoff/tools/iso.py "$O[2]" | grep -E '_END\.STR ' > $T/mov
while read n s z x; do dd if="$O[2]" of=$T/s2.bin bs=2352 skip=$s seek=$s count=$((z/2048)) conv=notrunc 2>/dev/null; k=$((k+1)); done < $T/mov
[ $k = 4 ] || { echo "expected 4 credits movies, found $k"; exit 1 }
one "$O[1]" "$S/LSF1.bin" "$P/LSF-English-$V-disc1.xdelta"
one "$O[2]" "$S/LSF2.bin" "$P/LSF-English-$V-disc2.xdelta"
one "$O[2]" $T/s2.bin "$P/LSF-English-$V-disc2-small.xdelta"
[[ "$(md5 -q "$O[1]") $(md5 -q "$O[2]")" = "$want" ]] && echo originals unchanged
