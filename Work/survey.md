# What needs English besides the script (survey, 23 Dec 2026)

Seen running = booted in the windowless emulator, each minigame program started directly on a scratch copy (`tools/bootexe.py`).

| Where | Japanese on screen | Work |
|---|---|---|
| Serving game (HAIZEN.EXE) | 5 dish names, about 15 short customer and Akane lines, own kana font (RESOURCE/FONT.TIM, which also has English letters) | text in the program, plus a title picture (ETC/HAIZEN.TIM) |
| Godriller shooter (SHOOT.EXE, S_TITLE.EXE) | only the title logo; score, menu and ticker are already English | one logo picture (ETC/TAITLE.TIM) |
| Menko cards (MENCO.EXE, MENCO.ARC) | none found in the first turns: already English ("CARD SELECT", "TURN 1/10"). Results screen not seen | none known; voices only |
| Title menu | 5 small pictures (START, HAJIME, TUDUKI, OPTION, OMAKE.TIM in DATA.ARC) | redraw, 256x16 each |
| Buttons | 戻る and 終了, two shades each (S_SYSTEM.BMP) | redraw |
| Main program | about 110 strings: save, load, card errors, options, disc swap, extras menu, places, names, date | as in DSV |
| Name entry | kana and kanji grid | English grid, as in DSV; same code shape |
| Backgrounds, event pictures | shop and school signs inside the art | done in v0.6.0: 29 backgrounds, 15 event pictures (`menus/SIGNS.md`) |
| Animated pictures (284 TML) | looked at, 23 Dec: event art, characters and faces. Japanese only on signs, an armband and goods in the art | done in v0.6.0 with their album copies; Mei's sign E_ST099 in v0.5.0; box print left |
| Opening movie | none seen at one frame per 2 s | none |
| Four ending movies (Akane, Homura, Mei, and SB: Hikari, END 04) | scrolling credits over stills, about 1 min 45 s each, 320x208, 15 fps | redraw as in DSV; last job |
| Songs | sung lyrics | stay Japanese |
