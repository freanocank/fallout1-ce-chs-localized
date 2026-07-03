# Fallout 1 中文本地化 / Fallout 1 Chinese Localization

[中文](README_ZH.md) | English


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

The following code blocks are preserved from the primary README. Commands, paths, and configuration keys are not translated; adjust them for the actual environment.

```
localization/
  ├── GBK/              ← GBK 编码汉化文件（✅ 推荐使用）
  │   ├── CUTS/         ← 过场字幕
  │   ├── DIALOG/       ← NPC 对话
  │   ├── GAME/         ← 系统消息
  │   ├── CREDITS.TXT
  │   └── QUOTES.TXT
  ├── UTF-8/            ← UTF-8 编码汉化文件（⚠️ 存在断行显示问题）
  │   ├── CUTS/
  │   ├── DIALOG/
  │   ├── GAME/
  │   ├── CREDITS.TXT
  │   └── QUOTES.TXT
  └── ENGLISH_BACKUP/   ← 原始英文备份（用于对照或恢复）

localization_tools/     ← 翻译工具
  ├── translator.py     ← AI 批量翻译脚本
  └── converter.py      ← UTF-8 转 GBK 编码转换
```

```ini
[MAIN]
SCR_WIDTH=1280
SCR_HEIGHT=720
WINDOWED=1
```

## Detailed Technical Notes

The primary README keeps the original technical details, history notes, full commands, and file layout. This file maintains the English version of the core documentation; consult the primary README code blocks and paths when exact commands are needed.
