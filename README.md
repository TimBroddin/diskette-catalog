# Diskette game catalog

[Diskette](https://diskette.run) uses this index to install games on six classic computer systems. Each entry points to a download hosted by its creator or a software archive. The game files stay on those servers.

| Amiga | ZX Spectrum | DOS |
| --- | --- | --- |
| ![Rotor Rescue](GameScreenshots/rotor-rescue.png) | ![Znake](GameScreenshots/znake.png) | ![Jetpack](GameScreenshots/jetpack.png) |
| **Commodore 64** | **Atari 8-bit** | **MSX** |
| ![C64 Maze](GameScreenshots/c64maze.png) | ![Gem Drop](GameScreenshots/gem-drop.png) | ![Westen House](GameScreenshots/westen-house.png) |

## How it works

The app and website ship a reviewed revision of [GameCatalog.json](GameCatalog.json) and [the screenshots](GameScreenshots). Opening a game link selects its catalog entry. Downloading starts when you choose **Install & play**.

Diskette checks each download's size and SHA-256 digest before importing it. Some games need an extra step.

- DOS entries name the executable. An optional `installer` selects a built-in setup routine and identifies the expected result.
- Amiga entries with `amiga1200` set to true start with the A1200 profile. The Amiga selections were tested with AROS.
- ZX Spectrum entries with `tape` use a 48K BASIC loader followed by one CODE block. Diskette prepares a Z80 snapshot with the listed entry address and verifies its digest.

## Suggest a game

Open an issue or pull request with the title, system, author, publisher's page, direct HTTPS download and terms of use. Include any controls needed to start. Please keep ROMs, disks, archives and firmware out of this repository.

For a pull request, use a unique lowercase slug as the ID, include English and Dutch descriptions, and add an emulator capture at `GameScreenshots/<id>.png`. Run `python3 validate.py` from the repository root. Test on a clean install with the default firmware before proposing a new entry.

The games and the content shown in the screenshots belong to their respective creators. A shareware listing may include only part of the game. Check each release's documentation for its terms.
