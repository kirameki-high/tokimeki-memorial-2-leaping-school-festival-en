# Leaping School Festival: start here

First look at **Tokimeki Memorial 2 Substories Vol. 2: Leaping School Festival** (PS1, Konami/KCE Tokyo, 29 March 2001). Written 23 Dec 2026 from a read-only look at copies of both discs. Nothing has been translated, patched or run.

**The short version:** it is the same kind of game as Dancing Summer Vacation (DSV) inside, at different addresses. The methods and much of the tooling carry over, but every address in the DSV tools has to be replaced. The script is about the same size.

"Found" = read from the disc or code. "Guess" = not checked.

## Discs (found)
| | Disc 1 | Disc 2 |
|---|---|---|
| Boot program | SLPM_867.75 (4 KB) | SLPM_867.76 (4 KB) |
| Data track MD5 | 9bdd627a9b705f508806007bbdfd4da9 | 4d1a5153fec8021b5f6ec6cdc08519f7 |
| Sectors | 267,524 | 293,801 |

- The originals are still .7z files in this folder. Each holds one .bin with a single data track (no CD audio) and a .cue. The .url file in the archive is not part of the game.
- Every small file (programs, scenes, pictures under 600 KB) is identical on both discs. The large files were not compared.
- The boot program is only a loader. The real program is **MAIN.EXE** (loads at 80028000, 0x4b000 bytes). Other programs: HAIZEN.EXE (cafeteria), MENCO.EXE (card game), SHOOT.EXE + S_TITLE.EXE (God Riller shooter), H_TITLE.EXE, END.EXE, NEXT.EXE. Text in the minigame programs has not been looked at.
- Movies: OPEN.STR on Disc 1; MOV/AK_END, HM_END, ME_END, SB_END.STR on Disc 2 (31.9 MB each). Not viewed.

## Script (found)
- 95 scene files in BIN to BIN5, loaded at **800a0000**. Plain Shift-JIS strings, reached by lui/addiu pairs, as in DSV.
- 13,376 displayed lines and 436 choices found; 6 more calls not resolved. 11,182 different strings, about 177,000 characters. Longest string 58 bytes. Only about 295 strings also appear in DSV.
- The player's name is written **主人公** (6 bytes) here, not 主役. `%e` (nickname) also appears.
- Largest scene file: SHMEND.BIN, 169,779 bytes. Median spare room in a file's last sector: 900 bytes.

## Functions in MAIN.EXE
| DSV | Here | What |
|---|---|---|
| 8001c5dc | 8002df98 | Add one line. Buffer 80075148, 256 bytes a line; row counter gp+124, row limit gp+100 |
| 800160a0 | 8002dc78 | Draw line. Columns gp+98; VRAM x starts at 512, as in DSV |
| 80015e48 | 8002d8a0 | Draw one letter (code identical in shape) |
| 8005bc08 | 80065d40 | BIOS font call B0:51h, so the text font is again the BIOS |
| 8001c894 | 8002fb38 | Add a choice |
| 8001c928 | 800302b0 (likely) | Last choice |
| 80017fd4 | 8002f714 (likely) | Play voice clip, a1 = clip name |
| 80019a34 | 80030f90 | Name entry grid (identical in shape) |
| 80016748 | not found | Wait for a button |

- **Font patch:** the letter and line functions take 8002d8a0-8002df97, 1,784 bytes. DSV's replacement used 2,668, helped by an unused function next door. Look for unused code (`deadcode.py`) or another place for the font.
- The player's name is read from *(80072924) + 4266, up to 3 letters.
- FONT3.TIM is a small picture font (letters and digits seen). Which screens use it is unknown.

## New in this game (from Japanese fan wikis; check in the game)
- No map to walk around. The route is chosen at the start.
- "Hesitation" choices: moving the cursor up and down can make a hidden choice appear. Test that it still works in English.
- Minigames: God Riller shooter (Mei), serving food (Akane), menko cards (Homura).
- Cast: Akane, Homura and Mei lead. Guests from the first game: Saki Nijino 虹野沙希, Rei Ijuin 伊集院レイ, and Yuko Asahina (one picture). Also the principal 爆裂山, Homura's grandfather 赤井燐吾, Akane's father, Fubuki Tachibana 橘吹雪, Natsumi Fujisawa 藤沢夏海.

## Next
1. Read the skill `ps1-tokimeki-translation`.
2. Unpack the discs into `Japanese/`, check the MD5s above, then make `Patches/`, `Work/` and `English/`.
3. Copy the tools from `../Dancing Summer Vacation/handoff/tools`, `Work/tools`, `Work/menus/tools` and `Work/emu`. Replace the addresses, the overlay base, the name token and the file names.
4. Run the original game in the windowless emulator first, then a one-line test, then the font.

`tools/find_functions.py` made the table above. File lists: `disc1_files.txt`, `disc2_files.txt`.

## Late learnings from Dancing Summer Vacation (23 Dec 2026, after v0.5)
These came after this note was first written, and are worth checking in work already started:
- **build.py:** copies made before this date place equally long strings in a random order, so two builds of the same script get different checksums. In `Work/tools/build.py`, change the sort to `key=lambda e:(-len(e),e)`. The copies in this folder and in DSV still have the old line.
- **Patches:** use `-B 134217728` with xdelta3. A 1 GB window pushed the Mac into swap. If a movie is redrawn, also make a small patch without it (about 1 MB instead of 80 MB in DSV).
- **Test scripts moved:** they are now in DSV's `Work/emu/coverage` (not `Work/emu/progress/t5`), described in `Work/emu/README.md`. They still contain an old scratch path.
- **Reaching the last lines:** random story flags stalled at about 82% of lines in DSV. `flags2.py`, `gate.py`, `reach.py` and `pdisc.py` got it to 98%.
- **Not faults in DSV:** a black screen after the credits when a test jumps straight to an ending, and blank rows in some menus (options cut from the original). Check the original game before treating these as bugs.
