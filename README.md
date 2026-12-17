# Diskette game catalog

[Diskette](https://diskette.run) uses this index to install games on six classic computer systems. Each entry points to a download hosted by its creator or a software archive. The game files stay on those servers.

| Amiga | ZX Spectrum | DOS |
| --- | --- | --- |
| ![Rotor Rescue](GameScreenshots/rotor-rescue.png) | ![Znake](GameScreenshots/znake.png) | ![Jetpack](GameScreenshots/jetpack.png) |
| **Commodore 64** | **Atari 8-bit** | **MSX** |
| ![C64 Maze](GameScreenshots/c64maze.png) | ![Gem Drop](GameScreenshots/gem-drop.png) | ![Westen House](GameScreenshots/westen-house.png) |

## Shareware classics

| [Wolfenstein 3D](https://www.classicdosgames.com/game/Wolfenstein_3D.html) | [DOOM](https://www.classicdosgames.com/game/Doom.html) | [Duke Nukem 3D](https://www.classicdosgames.com/game/Duke_Nukem_3D.html) |
| --- | --- | --- |
| ![Escape from Wolfenstein](GameScreenshots/wolf3d.png) | ![Knee-Deep in the Dead](GameScreenshots/doom.png) | ![L.A. Meltdown](GameScreenshots/duke3d.png) |

These three entries open the DOS catalog. Each download includes the game's first episode. Commander Keen 4, Heretic, Monster Bash and Raptor are also available as shareware.

[Epic Pinball](https://www.classicdosgames.com/game/Epic_Pinball.html) includes the Super Android shareware table. Diskette runs the original setup program to enable Sound Blaster audio.

## How it works

The optional `source` points to the creator, competition or archive page with release details. The app and website ship a reviewed revision of [GameCatalog.json](GameCatalog.json) and [the screenshots](GameScreenshots). Opening a game link selects its catalog entry. Downloading starts when you choose **Install & play**.

Diskette checks each download's size and SHA-256 digest before importing it. Some games need an extra step.

- DOS entries name the executable. An optional `installer` selects a built-in setup routine and identifies the expected result. The app handles Apogee setup, Jazz Jackrabbit and the DEICE installer used by DOOM and Heretic. Duke Nukem 3D and Raptor also need their own sound setup steps. The optional `featured` flag selects shareware classics for the opening section.
- Amiga entries with `amiga1200` set to true start with the A1200 profile. The Amiga selections were tested with AROS.
- ZX Spectrum entries with `tape` use a 48K BASIC loader followed by one or more CODE blocks. Diskette prepares a Z80 snapshot with the listed entry address and verifies its digest. When `systemVariables` is true, the snapshot includes OpenSE BASIC channel settings. A direct 48K Z80 download needs no tape recipe.
- MSX ZIP downloads specify a `member` with the exact cartridge path, byte count and SHA-256 digest. Diskette checks the archive and the extracted cartridge separately.
- Atari 8-bit games can use ATR disks or XEX executables.

The [C64 Games collection by wagiminator](https://github.com/wagiminator/C64-Games) is licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The screenshots of Fleetfoot, Gulp!, Gumdrop, Jetdash, Nighthold, Skyhop, Sunrush, Swarm, Thorn, Vexor and Zyron are resized emulator captures under the same license.

## Suggest a game

Open an issue or pull request with the title, system, author, publisher's page, direct HTTPS download and terms of use. Include any controls needed to start. Please keep ROMs, disks, archives and firmware out of this repository.

For a pull request, use a unique lowercase slug as the ID, include English and Dutch descriptions, and add an emulator capture at `GameScreenshots/<id>.png`. Run `python3 validate.py` from the repository root. Test on a clean install with the default firmware before proposing a new entry.

The games and the content shown in the screenshots belong to their respective creators. A shareware listing may include only part of the game. Check each release's documentation for its terms.
