# Fallout 1 Chinese Localization

English | [中文](README_ZH.md)

## Overview

 Fallout 1 Chinese localization patch repository based on the fallout1-ce-chs rendering engine, with GBK/UTF-8 text and tools.

## Key Capabilities

- Stores complete Chinese localized text.
- Includes encoding conversion and patch-related tools.
- Targets maintenance of the Fallout CE Chinese patch.

## Usage

 Place text files, run tools, and integrate with the target game/engine directories as described below.

## Notes

 Copyright, source, and upstream links are preserved in the original README.

## Command and Configuration Reference

The following code blocks keep commands, paths, filenames, and configuration keys literal; explanatory comments are translated for the English README.

```
localization/
  ├── GBK/              ← GBK-encoded Chinese localization files (recommended)
  │   ├── CUTS/         ← cutscene subtitles
  │   ├── DIALOG/       ← NPC dialogue
  │   ├── GAME/         ← system messages
  │   ├── CREDITS.TXT
  │   └── QUOTES.TXT
  ├── UTF-8/            ← UTF-8-encoded Chinese localization files (line wrapping issues)
  │   ├── CUTS/
  │   ├── DIALOG/
  │   ├── GAME/
  │   ├── CREDITS.TXT
  │   └── QUOTES.TXT
  └── ENGLISH_BACKUP/   ← original English backup for reference or restoration

localization_tools/     ← translation tools
  ├── translator.py     ← AI batch translation script
  └── converter.py      ← UTF-8 to GBK encoding converter
```

```ini
[MAIN]
SCR_WIDTH=1280
SCR_HEIGHT=720
WINDOWED=1
```

## Installation and Use

### Chinese-enabled Fallout CE engine

Use the platform-specific engine builds from the upstream `fallout1-ce-chs` release page when you are not using the bundled Windows package. Windows x64/x86, Android, iOS, and Linux builds are listed there.

### Complete Windows Chinese package

The repository release provides `fallout1-ce-chs-gbk.zip`, a ready-to-run Windows package that includes the Chinese-enabled Fallout CE executable, Chinese fonts, deployed GBK localization files, and configuration files. You still need the original game assets: `master.dat` and `critter.dat`.

### Windows steps

1. Prepare a legitimate Fallout 1 copy with `master.dat` and `critter.dat`.
2. Download and extract the Windows package.
3. Copy `master.dat` and `critter.dat` into the extracted directory.
4. Run `fallout-ce.exe`.

### macOS, Linux, Android, and iOS

1. Download the matching engine build from the upstream release page.
2. Prepare the original game resources according to the Fallout CE instructions.
3. Copy `DATA/TEXT/ENGLISH/` and `fonts/chs/` from the Windows package, or deploy files manually from `localization/GBK/`.
4. Ensure `fonts/chs/font.ini` uses `encoding=GBK`.
5. Start the game.

GBK is recommended. UTF-8 can run, but dialogue line wrapping is known to display incorrectly.

## Configuration

`fallout.cfg` controls asset paths such as `master_dat`, `critter_dat`, `master_patches`, and `critter_patches`. Adjust these values if your distribution uses different file-case conventions.

`f1_res.ini` controls resolution and window mode. Desktop users can choose any suitable resolution; tablet and phone users should use logical device resolution or calculate width from the target aspect ratio.

## Contributing

Current upstream goals include updating the base to v1.2 and backporting useful Fallout 2 / Sfall quality-of-life improvements where they fit Fallout 1.
