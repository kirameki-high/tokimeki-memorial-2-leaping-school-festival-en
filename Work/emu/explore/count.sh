#!/bin/zsh
# count.sh   gather every text log so far and count the English lines seen
cd "${0:A:h}/../.."; d=shown4/all; mkdir -p $d; for f in shown3/all/*.txt shown4/ex/*.txt shown4/ex2/*.txt(N) shown4/ex6/*.txt(N) shown4/hm/*.txt shown4/full*/*.txt(N) shown4/end/*.txt(N); do cp "$f" "$d/${${f//\//-}}"; done; python3 tools/seen.py $d
