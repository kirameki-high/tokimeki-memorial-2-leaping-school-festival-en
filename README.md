# Tokimeki Memorial 2 Substories: Leaping School Festival — PlayStation English patch

Tools, English script and notes for an unofficial English translation of *Tokimeki Memorial 2 Substories Vol. 2:
Leaping School Festival* (ときめきメモリアル2 Substories Leaping School Festival, Konami / KCE Tokyo, 2001,
PlayStation, two discs).

**Version 0.6.5 (30 December 2026).** The whole game is translated and still being tested. What changed in each
version, and how versions are numbered, is in [CHANGELOG.md](CHANGELOG.md). Get the patches from the
[Releases](https://github.com/kirameki-high/tokimeki-memorial-2-leaping-school-festival-en/releases) page.

- In English: every scene (13,812 lines and choices), menus, memory card messages, name entry, the diner game,
  background signs, the game logo and the credits of all four endings.
- A small Disc 2 patch leaves the credits in Japanese. They are videos, and redrawing them makes the full patch
  about 94 MB instead of 1 MB.

| | |
|---|---|
| ![Title screen with the logo and menu in English](screenshots/title.png) | ![Hikari at the school gate, asking to go around the festival together](screenshots/hikari-festival.png) |
| ![Hikari and Kotoko, with a choice of three replies](screenshots/choice.png) | ![Homura on patrol, shouting for people to make way](screenshots/homura-patrol.png) |

The names, honorifics and character voices follow the
[Dancing Summer Vacation](https://github.com/kirameki-high/tokimeki-memorial-2-dancing-summer-vacation-en) translation.
The translation and tools were made with Claude (Anthropic), directed by Craig.

## Disclaimer

This is an unofficial fan project, not affiliated with, endorsed by or sponsored by Konami. *Tokimeki Memorial*
and all related names, characters and artwork belong to Konami Digital Entertainment.

This repository contains no disc images, BIOS files, extracted pictures, video or Japanese script. The four screenshots above
show what the patch looks like, and their artwork belongs to Konami. You need your own copy of
the game. Only xdelta patches are ever released, never patched images.

## Which discs you need

The Japanese PlayStation version, both discs, as BIN/CUE images. Each disc is a single data track.

| Data track (MD5) | Disc 1 (SLPM-86775) | Disc 2 (SLPM-86776) |
|---|---|---|
| Original | `9bdd627a9b705f508806007bbdfd4da9` | `4d1a5153fec8021b5f6ec6cdc08519f7` |
| v0.6.5 | `a7d88183d0f994190bfac349d292cfd6` | `89f5c52109af972e6ff0a8d8a7d6b6d3` |
| v0.6.5 small | the same Disc 1 | `31b2ee9790806595fbc4977167a283af` |
| v0.6.4 | `11c5ab7e1d71e8c1f3022639e1ec8c8b` | `dd93d63331ebe3e9ff4126c6067805bd` |
| v0.6.4 small | the same Disc 1 | `dc3844489f26b151f59f2b8b563ffa6f` |
| v0.6.3 | `e7723fa7bf64dbd5fb52010c8327162b` | `8e9202998683699d14bbd830d3dad03f` |
| v0.6.3 small | the same Disc 1 | `27af5b04c0b2ccc8b068acb9776ebbd6` |
| v0.6.2 | `6afafa74783e0e36be9e01e4777c77b5` | `e9a5efe60e719287c02f8c929b03727b` |
| v0.6.2 small | the same Disc 1 | `9d1f93f156786912c896b3ffb8523784` |
| v0.6.1 | `d72ef7653e192be5f5f5ad82582235fd` | `2115d18b2c134485485bde20b819d572` |
| v0.6.1 small | the same Disc 1 | `76482234b68a4729a885697485b899aa` |

## Installing a patch

The patches go on the original Japanese discs, not on discs that already have an earlier version.

1. Work on a copy of each disc.
2. Patch each disc's `.bin` with the `.xdelta` file for the same disc:

   ```sh
   xdelta3 -d -s "ORIGINAL Disc 1.bin" "LSF-English-VERSION-disc1.xdelta" "NEW Disc 1.bin"
   ```

3. Give the new file the name that the `.cue` expects.
4. OpenEmu needs an `.m3u` text file listing both `.cue` files, one per line. Add that to the library.
5. Start from the title screen, not from a save state made with the Japanese version.

## Known limits

- Tested without a window in OpenEmu's PlayStation core with a Japanese BIOS. v0.6.2 was also checked in OpenEmu itself
  (title, name entry, saving, loading, disc change). Later versions have not been, and no version has been tried on a
  real PlayStation. The title screen, Options, name entry and first story lines of v0.6.4 were also seen in RetroArch's
  DuckStation core, and the title screen of v0.6.5 in both cores.
- 10,611 of the 10,619 different story lines have been seen in the running game in English, some of them by a test tool that
  switches on unusual branches. Of the other eight, two are in code the game never runs.
- All four endings and their credits have run, and full games have been played by the test tool from New Game to the
  credits. Three of those full games were on v0.5.0 and one on v0.6.1.
- Up to v0.6.3, the Options box is too narrow with a plain controller (no vibration): "Load Game" and "Load EVS" are cut
  off. They still work. v0.6.4 fixes this.
- All redrawn backgrounds, story pictures and album pages have been looked at in the running game.
- The memory card messages, the nickname line and most customer replies in the diner game were shown by the test tool, not
  reached by playing.
- In v0.6.2 and earlier, the orders and replies in the diner game are dark and hard to read. v0.6.3 fixes this.
- Small or cut-off print in the pictures is still in Japanese. [Work/menus/SIGNS.md](Work/menus/SIGNS.md) lists it, and
  marks the sign wordings that are guesses.
- Some staff names in the credits are best guesses, listed in [Work/menus/NOTES.md](Work/menus/NOTES.md).
- Memory card saves from the Japanese version have not been tested.

## What is where

| Folder | Contents |
|---|---|
| `translations/` | The English script, one file per scene, one line per line of the game. Names and style are in `STYLE.md` |
| `handoff/` | `01-progress.md` (state, commands, addresses), file lists, and tools that read the discs. Its `README.md` was written before translation began |
| `Work/tools/` | Checks the script, adds the narrow font, builds the discs and makes the patches |
| `Work/menus/` | Menu, name entry, diner game, sign, logo and credits work. Start with `NOTES.md` |
| `Work/emu/` | Runs a build without a window for testing (macOS, uses OpenEmu's own emulator core and BIOS) |

The folder names match the working folder on purpose: the tools find each other by these paths. `.gitignore` lets in
only named files, so a new tool folder has to be added there.

## Building

You need Python 3.10 or newer and `python3 -m pip install -r requirements.txt`. The `.sh` scripts, the fonts used for
pictures and the test emulator need macOS. `make_patches.sh` needs `xdelta3`.

Put the two images in a folder `Japanese/`, named `LSF Disc 1.bin` and `LSF Disc 2.bin`. Git ignores them, and the
originals are never changed. Run everything from the top folder.

**1. Get the Japanese script out of your own Disc 1.** The checker and the builder need it.

```sh
mkdir -p Work/x1
python3 handoff/tools/extract.py "Japanese/LSF Disc 1.bin" Work/x1
python3 handoff/tools/dump_script.py Work/x1/BIN Work/x1/BIN2 Work/x1/BIN3 Work/x1/BIN4 Work/x1/BIN5 > handoff/script_jp.tsv
```

**2. Check the translation.** It should end with `problems: 0`.

```sh
python3 Work/tools/checktr.py
```

**3. Build the script and font** onto writable copies of both discs:

```sh
python3 Work/tools/build.py "Japanese/LSF Disc 1.bin" "Japanese/LSF Disc 2.bin" COPY_1.bin COPY_2.bin
```

**4. Add the menus, pictures and credits.** `Work/menus/tools/build_menus.py SOURCE_BUILD NEW_BUILD` does this from
finished pictures and movies in `Work/menus/out/`, which are not in this repository because they contain game artwork.
`Work/menus/NOTES.md` says which tool makes each one.

**5. Make the patches** with `Work/tools/make_patches.sh "BUILD FOLDER" VERSION`. It checks that each patch rebuilds its
disc exactly.

Steps 1 to 3 were run on 24 December 2026 from only the files in this repository and the original discs, and gave
exactly the script build that v0.6.1 was made from. The steps are the same for v0.6.2 to v0.6.5. Steps 4 and 5 have only been run in the original working folder.

## Changing a line

Edit the scene's file in `translations/`, keeping the same number of lines, then run steps 2 to 5. `主人公` stands for
the player's name and `%e` for the nickname, so leave both as they are. The rest of the rules are in
[translations/STYLE.md](translations/STYLE.md).
