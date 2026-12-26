"""Проба-свідок: кирилиця в .ps1 мусить мати BOM.

Windows PowerShell 5.1 (той, що стоїть у власника за замовчуванням) читає
файл без BOM як ANSI, тобто в cp1251. Українські слова в такому файлі
перетворюються на сміття, і REPL-свідчення `(визначити …)` не збігається
з очікуваним — проба падає через кодування, а не через код.

Тому кожен .ps1, у якому є хоч один не-ASCII знак, мусить починатися з
BOM UTF-8. Файл без таких знаків BOM не потребує.

Запуск: python3 tools/tests/ps1-encoding-guard.py
"""

from __future__ import annotations

import sys
from pathlib import Path

BOM = b"\xef\xbb\xbf"
ROOT = Path(__file__).resolve().parents[2]


def offenders() -> list[str]:
    found = []
    for path in sorted(ROOT.rglob("*.ps1")):
        if ".git" in path.parts:
            continue
        raw = path.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            found.append(f"{path.relative_to(ROOT)}: не UTF-8 ({exc})")
            continue
        if any(ord(char) > 127 for char in text) and not raw.startswith(BOM):
            found.append(f"{path.relative_to(ROOT)}: кирилиця без BOM UTF-8")
    return found


def utf8_console() -> None:
    """Windows-консоль кодує вивід у cp1252/cp1251 — український текст її валить.

    Той самий клас, що й у .ps1 із кирилицею: краще перевести вивід на UTF-8,
    ніж падати на власному повідомленні.
    """
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError, OSError):
            pass


def main() -> int:
    utf8_console()
    found = offenders()
    if found:
        print("ПОМИЛКА: .ps1 із кирилицею без BOM — Windows PowerShell 5.1 прочитає як cp1251")
        for line in found:
            print("  " + line)
        return 1
    print("Гаразд: усі .ps1 із кирилицею починаються з BOM UTF-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
