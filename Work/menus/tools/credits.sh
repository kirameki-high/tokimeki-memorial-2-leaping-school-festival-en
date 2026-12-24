#!/bin/zsh
# credits.sh   redraw the credits text into all four ending movies (menus/out/mov) after editing credtext.py. Needs the clean pictures in menus/x/mov; about 2 minutes
cd "${0:A:h}/../x/mov"; mkdir -p new; python3 ../../tools/credtext.py || exit 1
for k in AK HM ME SB; do ./credenc jp/${k}_END.STR $k new/${k}_END.STR | grep "max codes" && cp new/${k}_END.STR ../../out/mov/ || exit 1; done
