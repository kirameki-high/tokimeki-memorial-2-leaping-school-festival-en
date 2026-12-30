# 01 Progress (23 Dec 2026)

## State
- Originals: `Japanese/LSF Disc 1.bin`, `LSF Disc 2.bin` (read-only, MD5s match README).
- **Script: all 13,812 rows have an English draft** (`translations/*.txt`, one file per overlay). `checktr.py` finds no problems and every overlay fits.
- Builds in `Work/`: `LSF original` (unpatched), `LSF test1` (one line), `LSF test2` (font, opening scene), `LSF test3` (whole script draft), **`LSF test4`** (test3 plus menus, name entry, save messages, diner game, pictures and English ending credits; made by `Work/menus/tools/build_menus.py`, see `Work/menus/NOTES.md`). **`LSF test5`** = test4 plus Mei's poster in English (E_ST099.TML and its album copies L_/S_ST099.BMP, made by `menus/tools/poster.py`; seen running in the festival scene). Builds now use semantic versions (Craig, 2026-12-24): test5 = 0.5.0, **`LSF v0.6.1`** (2026-12-24, newest; v0.6.0 without Homura's armband) = new script build `LSF script v0.6.0` plus menus, English signs and logo; see `CHANGELOG.md` and `translations/VERSION`.
- **Newest: `LSF v0.6.5`** (from `LSF script proofread`): proofread script, version number on the title screen. Patches in `Patches/v0.6.5`, published 2026-12-30 with Craig's OK. Checked 2026-12-29: `tools/readback.py`, and every changed line seen in the windowless emulator.
- **Previous release: `LSF v0.6.4`** (from `LSF script v0.6.2`): Options box fix, patches in `Patches/v0.6.4`, published 2026-12-25 with Craig's OK. Seen with both controller types in DuckStation and with vibration in OpenEmu's core.
- **Second emulator:** RetroArch's DuckStation core, through DSV's `Work/emu/run.sh` with `LR=` the core and `LRSYS=` OpenEmu's BIOS folder. Plain controller by default; `LROPT="duckstation_Controller1.Type=AnalogController;duckstation_Controller1.ForceAnalogOnReset=true"` gives vibration. Title, Options, name entry and the first story lines seen there in v0.6.4.
- **Before that: `LSF v0.6.3`** (from the same `LSF script v0.6.2`): diner and God Riller fixes, seen running; patches in `Patches/v0.6.3`, published 2026-12-24 with Craig's OK. Ask again for each later version.
- **Before that: `LSF v0.6.2`** (from `LSF script v0.6.2`): fixes listed in `CHANGELOG.md`. `Work/tools/thirdline.py 424` lists third lines the button icon would cover (now none); `Work/menus/tools/credits.sh` redraws the credits. The Japanese movies it reads are in `Work/menus/x/mov/jp`.
- `../Screenshots v0.6.1`: clean pictures for the release page, not in the repo. `emu/shots.sh OUT N SCENE...` takes more.
- Patches: `Patches/v0.6.2`, made and proved by `Work/tools/make_patches.sh "LSF v0.6.2" v0.6.2` (disc 1, disc 2, and a small disc 2 with Japanese credits).
- Second explorer pass finished (51 scenes, no stops, about 97% of lines). Third pass on v0.6.2 (`emu/explore/todo_late.txt`, seeds 3 and 4) added nothing by itself.
- **Secret giant-robot ending** (SHM1103, SAK1103, SME1103): the hidden "hesitation" option at a festival-day choice, with two of the story flags 800108a0, 800108a1, 800108a2 set to 1 (SHM1103 checks a1 and a2). `FF=emu/explore/robot.txt ./emu/explore/ex.sh sHm1103 60000 5` forces it. Seen in v0.6.2 in all three routes, no stops: 10,366 of 10,619 lines (98%). What is left (`emu/explore/unseen.txt`) is mostly single lines right after a choice, and the nickname line %e.
- Still to do: finish testing, second source for Tojo, uncertain staff names in the credits.

- **Repo:** https://github.com/kirameki-high/tokimeki-memorial-2-leaping-school-festival-en (public, made 2026-12-24). This game folder is its working copy, branch `main`. `.gitignore` lets in only named files, so disc data, pictures, dumps and patches stay out. Commit as kirameki-high with the GitHub no-reply address (set in the folder's git config).

## Testing
- **Seen running in LSF test4:** title menu, name entry ("Tanaka Kenji"), name in story text, options, save, overwrite, load from a fresh boot, extras, free talk list, disc message and swap, diner game, all four endings with their credits and back to the title.
- **Seen running in LSF test3:** 7,400 of 10,619 different lines; 9 of 17 full playthroughs reached the credits.
- **Only file checks so far:** the other lines, %e, card error messages, OpenEmu (all checked since, see below).
- **Running / to resume:** `Work/emu/explore/pool.sh 60000 1 2` tries every choice with random story flags in the scenes of `emu/explore/todo.txt` (results `Work/shown4/ex`, finished scenes in `done.1`, just start it again to resume). Full games: `B="LSF test4/LSF test4.m3u" ST=t4jump IDLE=16000 EV=40 D=shown4/fullN ./emu/jump.sh 250000 N sStart`. Homura's late scenes: `shown4/hm`.
- Count what has been seen: `emu/explore/count.sh` (gathers all logs, prints lines seen per scene). The route number at 800110b4 (1, 2 or 3) opens most hidden branches: with it, SMY1024 went from 14% to 99%.
- States for test4: `emu/states/t4title`, `t4jump` (name typed, Disc 1), `t4end` (name typed, Disc 2 in the drive, use with `emu/d2/d2.m3u`). Remake them after changing MAIN.EXE.
- States for v0.6.0: `t6title`, `t6jump` (Disc 1), `t6end` (Disc 2, use with `emu/d26/d2.m3u`). `emu/tour.sh OUT N SCENE...` jumps to scenes and takes a picture every 4 presses, to look at art.
- A scene opened by jumping has no route set, so afterwards the same morning repeats. That is not a game bug.

## Commands (from Work/)
- `tools/checktr.py` checks every `translations/*.txt`; `tools/rebuild.sh "BUILD NAME"` checks, builds from fresh copies, verifies the originals.
- `tools/dr.py -p NAME...` prints the Japanese of a scene, one speech per line, with English already used elsewhere. `tools/dr.py -w NAME...` turns `draft/NAME` (row number, then English) into `translations/NAME.txt`: labels, brackets and line breaks are added, and lines that are too long are refused. Since v0.6.0 **edit `translations/NAME.txt` directly**: spelling changes were made there, so the drafts are out of date (and are not in the repo).
- `tools/fix.py` changes single lines: `== NAME`, then `row new English`, on standard input.
- `emu/pool.sh FRAMES SEED JOBS` plays every scene in `emu/scenes.txt`; text and pictures go to `shown3/play`. `emu/jump.sh FRAMES SEED SCENE` plays one. Both start from `emu/states/t3jump` (name entry, before the first scene loads); that state holds the test3 program, so remake it after changing MAIN.EXE.
- `tools/tm.py DIR NAME` / `tools/tm.py -w DIR NAME` reuse lines already translated; `tools/review.py` writes `translations/review.html`.
- `emu/run.sh "GAME.m3u" ...` as in DSV's emu README. `emu/states/ok2` is a state at the last name screen of LSF test2 (old program inside: remake after changing MAIN.EXE).
- Title to first scene: `run=2700 tap=start:6:200 tap=start:6:400 tap=start:6:300 tap=circle:6:300 tap=circle:6:300 mash=circle:8:6:40 tap=triangle:6:120 mash=circle:8:6:40 tap=triangle:6:120 tap=circle:6:300`.
- `tools/bootexe.py COPY PROGRAM.EXE` starts a minigame directly on a scratch copy.

## Addresses found (besides README)
| Address | What |
|---|---|
| 8002dffc | wait for a button at the end of a page (a1 = source file name) |
| 800302b0 | show the menu (calls 8002fbcc) |
| 8002d8a0, 8002db7c, 8002daf8 | one letter, one cell to VRAM, clear box: left untouched |
| 80055210-80055e27 | unused code, now holds the proportional renderer and font (2,591 of 3,096 bytes) |
| gp = 80071f10 | text buffer 80075148; choice count 80071f8e; choices 80073d20, 258 bytes each |
| 800110a2, 800110aa | player's surname and given name, 8 bytes each |
| 8007236c | "sStart", the first scene's name. Overwriting it during name entry jumps to any scene (works) |

## Test notes, evening of 2026-12-23
- Full games from New Game to the credits and back to the title: `shown4/full31`, `full32`, `full33`, no stops.
- Jumping straight to a November 1 scene makes November 2 repeat for ever. That is the jump, not the game: S1102M picks the scene from marks at 800101cb (Homura), 80010199 (Akane) and 800102f7 (Mei). Set one to 1 with `hex=`. The untouched Japanese scenes do the same.
- Garbage in a log during the diner is the logger: HAIZEN.EXE loads over MAIN.EXE.
- `emu/explore/reach.py` splits unseen lines into reachable and dead code: only 2 are dead. `emu/explore/pool.sh 60000 1 2` works through `todo.txt` and can be restarted.
- `tools/make_patches.sh "LSF test5" VERSION` tried once: disc 1 0.8 MB, disc 2 93 MB, small disc 2 (Japanese credits) 0.8 MB; each rebuilds its disc exactly. No release patches made yet.
- Homura's November 2, the change to Disc 2, November 3 and the credits run in LSF test5 (`Work/shown4/hm2/late2`). It ended on Hikari's normal ending, because a jump skips the earlier days that earn Homura's. Homura's own ending was seen separately by jumping to it.
- States `emu/states/t5jump` and `t5title` come from test5's own boot (`emu/newname.py` makes them). `t4jump` holds a program from before the disc message fix, so it still shows "Insert DISC 2    In"; the message is clean in test5.
- **Hidden option:** in 14 scenes (17 menus) a flag at 8007226a is set just before the menu. Moving the cursor 5 or more times without choosing ends the menu and gives choice result 100 (800110b4), which leads to its own lines. No extra on-screen text.
- Minigames all start through 80033224. Results: 8001000a (God Riller), 80010016 (diner), 1 or 2.
- First explorer pass (seed 1, `shown4/ex`): 9,892 of 10,619 lines seen. Second pass (seed 2, `shown4/ex2`): the explorer now uses the hidden option, steps past minigames with each result, and tries flags it used to skip. Restart with `emu/explore/pool.sh 60000 2 3`. `emu/psx_v1*` is the older driver.
- **Memory card messages:** 8003c628 shows message a0 (1-33, table 80029b90; numbers pointing at 8003c910 are unused). `hex=8003c638:NN001024` at the title, then Continue, forces message NN. All seen in v0.6.2, English and inside their boxes.
- **Nickname (%e):** *(8007294c) points to a character number followed by the nickname (normally 80013000). The line shows only if the number is the speaker's: Hikari 2, Kotoko 3, Miyuki 4 (guess from the scene), Akane 5, Homura 7, others in `emu/explore/pass6.sh`. `hex=80013000:054b656e6e7900` makes Akane say Kenny; seen in v0.6.2.
- **Fourth pass:** `emu/explore/pass6.sh 4` (driver `emu/psx_lsf4.m`, build with `clang -arch x86_64 -O2 -fobjc-arc -framework Cocoa`): nickname on, every frame logged to `*_lines.txt`. Finished scenes in `Work/shown4/ex6/done.6`; run again to resume. Finished 2026-12-24, plus seed 7 on ten scenes: 10,611 of 10,619 lines seen, no stops; the last six reachable ones are in `emu/explore/unseen.txt`.
- **Pictures and diner check (2026-12-24):** all 29 backgrounds (`emu/explore/bg.sh`), ten animated story pictures (`emu/explore/ev.sh`; E_ME016B is used by no scene), 37 album pages and the 12 diner replies seen in the game. Replies: `hex=80031d6c:LLHH` (low half of the string's address) puts one in Akane's "Coming!" bubble; order names are pointers at 8005ecd0-8005ed00.
- **Left before 1.0.0:** sign wordings marked (?) in `SIGNS.md`, unconfirmed staff names.
- **OpenEmu check (2026-12-24, v0.6.2):** OpenEmu reads the physical keyboard directly, so key presses from computer control never reach the game, in the background or full screen. Way round it: Controls > Quick Load works in the background, and OpenEmu's quick save file is the core's own full state. `savef=FILE` in `emu/psx_lsf4.m` writes that kind, `shown6/tostate.sh FILE` (local) copies it into the slot; make a Quick Save in OpenEmu once first.
  - Seen in OpenEmu: opening movie, title screen, name entry, story text, saving ("Save complete"), loading that save to the day's Save/Continue menu, "Insert DISC 2". The card file OpenEmu wrote also loads from a fresh boot in the test emulator.
  - Disc 2 chosen by Craig in the gear menu: the game went on to Save/Continue by itself. Only real key presses in this game are unconfirmed.
