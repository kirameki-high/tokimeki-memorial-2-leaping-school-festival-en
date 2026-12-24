#!/bin/zsh
# rebuild.sh "BUILD NAME": check every line, build Work/NAME from fresh copies of the originals, confirm the originals are unchanged
cd "${0:A:h}/.."; O="${1:?build name}"; python3 tools/checktr.py | grep -v 'lines, wid' | cut -c1-330
python3 tools/build.py | grep BIG && exit 1
A="../Japanese/LSF Disc 1.bin"; B="../Japanese/LSF Disc 2.bin"; mkdir -p "$O"
cp -c -f "$A" "$O/LSF1.bin"; cp -c -f "$B" "$O/LSF2.bin"; chmod u+w "$O"/*.bin
cp "LSF original/LSF1.cue" "LSF original/LSF2.cue" "$O/"; cp "LSF original/LSF original.m3u" "$O/$O.m3u"
python3 tools/build.py "$A" "$B" "$O/LSF1.bin" "$O/LSF2.bin" | grep -E 'ok|BIG'
[[ "$(md5 -q "$A" "$B" | tr '\n' ' ')" == "9bdd627a9b705f508806007bbdfd4da9 4d1a5153fec8021b5f6ec6cdc08519f7 " ]] && echo originals unchanged || echo ORIGINALS DIFFER
