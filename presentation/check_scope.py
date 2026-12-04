#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Гейт межі правки для презентації (INC-498).

Причина: агент змінив польський файл, коли просили лише український.
Межа правки мусить бути машинною, а не обіцянкою.

Правило: у presentation/.scope лежить перелік файлів, які власник дозволив
змінити в цій задачі. Хук pre-commit блокує коміт, якщо в presentation/
змінився файл, якого немає в .scope.

Використання:
    python3 presentation/check_scope.py            # staged-файли (хук)
    python3 presentation/check_scope.py --selftest # самоперевірка
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SCOPE = HERE / ".scope"
GUARD_FILES = {"presentation/.scope", "presentation/check_scope.py"}


def staged_presentation_files() -> list[str]:
    out = subprocess.run(
        ["git", "-C", str(ROOT), "diff", "--cached", "--name-only"],
        capture_output=True, text=True, check=False,
    ).stdout
    return [line for line in out.splitlines() if line.startswith("presentation/")]


def allowed_files() -> set[str] | None:
    if not SCOPE.exists():
        return None
    raw = SCOPE.read_text(encoding="utf-8").splitlines()
    return {line.strip() for line in raw if line.strip() and not line.strip().startswith("#")}


def check(files: list[str], allowed: set[str] | None) -> tuple[int, str]:
    if allowed is None:
        return 1, "немає presentation/.scope — коміт у presentation/ заблоковано"
    outside = [f for f in files if f not in allowed and f not in GUARD_FILES]
    if outside:
        return 1, "файли поза межею правки: " + ", ".join(outside)
    inside = [f for f in files if f not in GUARD_FILES]
    return 0, f"у межах: {len(inside)} файл(ів)"


def selftest() -> int:
    ok = True
    code, _ = check(["presentation/a.pdf"], {"presentation/a.pdf"})
    ok &= code == 0
    code, _ = check(["presentation/b.pdf"], {"presentation/a.pdf"})
    ok &= code == 1
    code, _ = check(["presentation/a.pdf"], None)
    ok &= code == 1
    code, _ = check([], {"presentation/a.pdf"})
    ok &= code == 0
    print("selftest:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    files = staged_presentation_files()
    code, message = check(files, allowed_files())
    print(("✅ " if code == 0 else "❌ ") + message, file=sys.stdout if code == 0 else sys.stderr)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
