# Fallout 1 中文本地化 / Fallout 1 Chinese Localization

English | [中文](README_ZH.md)


## Overview

 Fallout 1 Chinese localization patch repository based on the fallout1-ce-chs rendering engine, with GBK/UTF-8 text and tools.

## Key Capabilities

- Stores complete Chinese localized text.
- Includes encoding conversion and patch-related tools.
- Targets maintenance of the Fallout CE Chinese patch.

## Usage

 Place text files, run tools, and integrate with the target game/engine directories as described below.

## Status

 This repository is maintained or used according to the current README notes.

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

## Detailed Technical Notes

The primary README keeps the original technical details, history notes, full commands, and file layout. This file maintains the English version of the core documentation; consult the primary README code blocks and paths when exact commands are needed.
