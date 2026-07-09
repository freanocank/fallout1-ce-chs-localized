# Fallout 1 Chinese Localization

English | [中文](README_ZH.md)

Fallout 1 Chinese localization resources and maintenance tools, based on the Chinese rendering work in [yurikaka/fallout1-ce-chs](https://github.com/yurikaka/fallout1-ce-chs).

This repository and its release packages do not include `master.dat`, `critter.dat`, or other commercial game data. You need to own an original copy of Fallout 1.

## Download

| Item | Link |
|------|------|
| Windows Chinese runtime package, without commercial game data | [fallout1-ce-chs-gbk.zip](https://github.com/tzwkb/fallout1-ce-chs-localized/releases/download/v1.0.0/fallout1-ce-chs-gbk.zip) |

Windows users can use the release package directly after adding their own original game data. Other platforms should follow [docs/INSTALL.md](docs/INSTALL.md).

## Quick Start

1. Download and extract `fallout1-ce-chs-gbk.zip`.
2. Copy `master.dat` and `critter.dat` from your original Fallout 1 copy into the extracted directory.
3. Run `fallout-ce.exe`.

The package includes the Chinese-enabled engine, font configuration, and deployed GBK localization text.

## Repository Layout

```text
localization/          Chinese localization resources
localization_tools/    Translation and encoding conversion tools
scripts/               Repository health checks and maintenance scripts
src/                   Fallout CE engine source
os/                    Android, iOS, macOS, and Windows project files
third_party/           Third-party dependency wrappers
docs/                  Installation, build, release, legal, and maintenance notes
```

## Documentation

- [Installation](docs/INSTALL.md)
- [Localization resources](docs/LOCALIZATION.md)
- [Tools](docs/TOOLS.md)
- [Build notes](docs/BUILD.md)
- [Release notes](docs/RELEASE.md)
- [Legal and source notes](docs/LEGAL.md)

## Maintenance Check

```bash
pip install -r requirements.txt
python3 scripts/check_repo_health.py
```

The check covers repository hygiene, Python syntax, and basic encoding validity. It does not compare GBK and UTF-8 localization text differences.

## Localization Source

The GBK Chinese localization text was collected from publicly circulating network resources. Original author attribution appears to have been lost during redistribution. This project does not claim exclusive rights over the original translated text.

If you are an original translator or rights holder, please contact the maintainer through the currently available project channels so attribution, source notes, removal requests, or a better distribution arrangement can be handled.

## License and Rights

- Engine source: [Sustainable Use License](LICENSE.md)
- Fallout 1 and commercial game data: Interplay Productions / Bethesda Softworks and other rights holders
- Users must provide their own original game data files
