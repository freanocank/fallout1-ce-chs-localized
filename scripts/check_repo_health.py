#!/usr/bin/env python3
from __future__ import annotations

import py_compile
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def fail(message: str, failures: list[str]) -> None:
    failures.append(message)


def require_file(path: str, failures: list[str]) -> None:
    if not (ROOT / path).is_file():
        fail(f"missing required file: {path}", failures)


def require_text(path: str, needle: str, failures: list[str]) -> None:
    file_path = ROOT / path
    if not file_path.is_file():
        fail(f"missing file for content check: {path}", failures)
        return

    text = file_path.read_text(encoding="utf-8")
    if needle not in text:
        fail(f"{path} is missing: {needle}", failures)


def require_lf(path: str, failures: list[str]) -> None:
    file_path = ROOT / path
    if not file_path.is_file():
        fail(f"missing file for line ending check: {path}", failures)
        return

    data = file_path.read_bytes()
    if b"\r\n" in data or b"\r" in data:
        fail(f"{path} must use LF line endings", failures)
    if data and not data.endswith(b"\n"):
        fail(f"{path} must end with a newline", failures)


def require_decodable_tree(path: str, encoding: str, failures: list[str]) -> None:
    root = ROOT / path
    if not root.is_dir():
        fail(f"missing localization directory: {path}", failures)
        return

    for file_path in root.rglob("*"):
        if not file_path.is_file():
            continue
        try:
            file_path.read_bytes().decode(encoding)
        except UnicodeDecodeError as exc:
            rel = file_path.relative_to(ROOT)
            fail(f"{rel} is not valid {encoding}: {exc}", failures)


def check_python_syntax(failures: list[str]) -> None:
    for rel in ("localization_tools/converter.py", "localization_tools/translator.py"):
        try:
            py_compile.compile(str(ROOT / rel), doraise=True)
        except py_compile.PyCompileError as exc:
            fail(f"{rel} does not compile: {exc.msg}", failures)


def check_no_lossy_encoding_handlers(failures: list[str]) -> None:
    for rel in ("localization_tools/converter.py", "localization_tools/translator.py"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        for needle in ("errors='ignore'", 'errors="ignore"', "errors='replace'", 'errors="replace"'):
            if needle in text:
                fail(f"{rel} uses lossy encoding handler: {needle}", failures)


def main() -> int:
    failures: list[str] = []

    for path in (
        "README.md",
        "README_ZH.md",
        "LICENSE.md",
        ".gitignore",
        ".gitattributes",
        "requirements.txt",
        "docs/INSTALL.md",
        "docs/LOCALIZATION.md",
        "docs/TOOLS.md",
        "docs/BUILD.md",
        "docs/RELEASE.md",
        "docs/LEGAL.md",
    ):
        require_file(path, failures)

    require_text("requirements.txt", "requests", failures)
    require_text("requirements.txt", "chardet", failures)

    require_text(".gitattributes", "*.py text eol=lf", failures)
    require_text(".gitattributes", "localization/** -text", failures)
    require_text(".gitattributes", "LICENSE.md text eol=lf", failures)

    for pattern in (
        ".venv/",
        "translator_config.json",
        "unified_translation_progress.pkl",
        "fallout_translator.log",
        "ENGLISH_UTF8_BACKUP/",
    ):
        require_text(".gitignore", pattern, failures)

    for path in (
        "README.md",
        "README_ZH.md",
        ".gitattributes",
        ".gitignore",
        "requirements.txt",
        "localization_tools/converter.py",
        "localization_tools/translator.py",
        "scripts/check_repo_health.py",
        "docs/INSTALL.md",
        "docs/LOCALIZATION.md",
        "docs/TOOLS.md",
        "docs/BUILD.md",
        "docs/RELEASE.md",
        "docs/LEGAL.md",
    ):
        require_lf(path, failures)

    require_decodable_tree("localization/UTF-8", "utf-8", failures)
    require_decodable_tree("localization/GBK", "gbk", failures)
    check_python_syntax(failures)
    check_no_lossy_encoding_handlers(failures)

    if failures:
        print("Repo health check failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("Repo health check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
