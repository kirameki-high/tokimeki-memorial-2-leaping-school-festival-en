# Menus, minigames and credits (Leaping School Festival)

Build: from `Work`, `python3 -W ignore menus/tools/build_menus.py "LSF test3" "NEW FOLDER"`. It copies a finished script build and adds everything below; the output folder must be new. Text to edit: `menus/exe_en.tsv` (main program), `tools/haizentext.py` (diner game), `tools/nameentry.py` (name entry), `tools/credtext.py` (credits).

## Things to know
- Menu, save and disc messages: one letter fills one 12-16 px cell, even a half-width letter. A strip holds 16 cells; more than that wraps and repeats its first letters.
- Disc messages are copied with a fixed length (33 and 31 bytes). Use full-width letters, exactly 16 cells ("Insert") and 15 cells ("Not").
- Save slot line holds 14 cells, so the weekday is one letter and night is Ngt.
- Name entry: Circle picks, Cross deletes, START ends. (DSV used Triangle.) Six letters per name.
- Title screen version: `stamp.py` writes `translations/VERSION` on TITLE00.BMP at every menus build. Raise VERSION before building whenever code or text changes, test builds too (Craig, 2026-12-29).
- Options box: its width comes from the longest line. With a plain controller the vibration line is missing, so the three volume lines keep the Japanese length (`exetext.py`, same fix as DSV v0.7.1).
- Diner narrow letters come from RESOURCE/KANJI11.TIS. Their palettes (video memory 1008,492 to 499, inside the file) were half-bright and see-through, so `haizentext.font` makes them solid white. `<BR>` splits a bubble; keep a line to about 13 letters or it leaves the screen at the side seats.
- Diner counter: `%d` plus six wide letters is all its slot holds. God Riller's "Zanki" (spare ships) is replaced in `build_menus.py`.
- Diner title card: `pictures.wallpaper` swaps the logo on the wall; the girl is fenced off with polygons.
- Whole album without playing: the line below, plus 64 bytes of `01` at 80012800, 80012840, 80012880 and 800128c0; Disc 2 in.
- Diner speech bubbles were sized 12 px a letter and are now 8 px (code at 8003682c).
- Menko: the screen texts are already English. Album graphics too.
- Extras without finishing the game: from the title, `hex=80033d84:87d0000c hex=80012806:010101010101`, then Circle.

## Ending credits
- Four movies on Disc 2: MOV/AK_END, HM_END, ME_END, SB_END (SB = Hikari's). 320x208, 1,560 frames, 15 a second. All four carry the same text, scrolling 2.9 px a frame until frame 1475.
- Behind it are ten still pictures, 240x180 inside black borders. They change at frames 155, 295, 435, 575, 715, 855, 995, 1135 and 1275 and fade through black. Picture is black from frame 1500, text stays.
- Steps, run in `menus/x/mov`: `credscroll NAME` (scroll position, NAME.off), `credmask NAME` (letter mask), `credunion.py` (joins the four masks), `credplate STR ALL.raw NAME.off NAME` (clean pictures), `credtext.py` (END.txt8), `credenc STR NAME out.STR` (draws and encodes into the same sectors). The decoder and encoder reproduce all 6,240 original frames bit for bit.
- The clean pictures come only from frames where no letter covered them. Nothing was painted.

### Name readings that are a best guess
From DSV's credits or a source: the main cast, most KCE Tokyo and Studio Foma staff, Shigenori Kageyama (MyAnimeList), Sachiko Sugawara (tvtropes). Same as DSV, from the MobyGames list for that game: Studio Foma, Yoshitaka Sakemi (酒見義敬), Masayoshi Takahashi (高橋将喜); sources in DSV `Work/menus/STAFF.md`. Not confirmed: Hideyuki Niisato (新里英之; DSV uses this from Anime News Network, MobyGames has Shinzato), Motohiro Katsume, Tsutomu Fukada, Rei Ishida, Katsuhisa Ishino, Yoshimi Fukuda, Toshiro Chiba, Hisashi Wada, Yuriko Takase, Makiko Doi, Shiho Oshikiri, Maki Miyamura, Reiko Kitajima, Natsue Sasaki, Koji Nakano, Sayaka Yamaoka, Taku Urabe, Fumiyuki Ubukata, Hideaki Shirakabe, Yuichi Uemura, Yoshitaka Shirai, Yoshito Kuwa, Ryota Nakada, Tsutomu Oshiro, Toyohiro Okada, Akiko Asaki, Jun Uemura, Kazuo Sakai, Koji Ogawa, Mitsunori Matsumoto (DSV: Doppe Matsumoto may be the same person), Mitsutoshi Hirose, Masashi Takehiro, Yoshio Tsuru, Mika Watanabe, Nana Shibata, Mitsuhiro Tada, Haruko Kitahama, Masaaki Okura; and the character name Osawa.

## Watching an ending quickly
Start the emulator with an m3u that lists Disc 2 first, make New Game accept it (`hex=80033d0c:02000424` at the title), enter a name, then write the scene name (sAkend, sHmend, sMeend, sHkend) at 8007236c. Swapping discs without the game's own prompt leaves it with Disc 1's file positions and it stalls on an empty box; that is a testing artefact.

## Mei's poster
`tools/poster.py` rewrites E_ST099.TML (scenes SHM1103 and SAK1103) and the album copies. It covers the writing with pieces of the same paper and draws new letters; screen pixels are 1.6 times as tall as wide, so letters are drawn square and squashed. Japanese: 犬とヤマザル立入禁止!! / 愚民との(すごい)差 / すばらしいメイ / がるるる.

## Signs and logo (v0.6.0)
Run in `Work/menus`: `tools/logo.py` (title screen TITLE00.BMP), `tools/signs.py [NAME...]` (backgrounds, L_ album pictures, animated E_*.TML; jobs in `signjobs.py`), then `tools/thumbs.py` (S_ thumbnails and the faded logo on NOWPRINTING.BMP). `x/bmp` and `x/tml` are links to `Work/x`. The title logo is DSV's drawing at 1.0506 x 1.0416 size, so DSV's English letters fit with that scale. The opening movie fades to white and has no logo. Look at results with `tools/zoom.py` and `tools/signsheet.py`; wording in `SIGNS.md`.
