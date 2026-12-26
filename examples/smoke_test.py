"""Smoke-тест примеров: запускает каждый файл 0*.py и проверяет код возврата.

Запуск: python3 smoke_test.py
"""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
SCRIPTS = sorted(path.name for path in ROOT.glob("0*.py"))


def run(name):
    res = subprocess.run(
        [sys.executable, name],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
    )
    if res.returncode != 0:
        print(f"FAIL {name}\n{res.stdout}\n{res.stderr}", file=sys.stderr)
        raise SystemExit(1)
    print(f"ok   {name} ({len(res.stdout.splitlines())} строк вывода)")


def main():
    assert SCRIPTS, "в examples нет файлов 0*.py"
    for name in SCRIPTS:
        run(name)

    # Строки солируются, числа — нет.
    def probe(seed):
        env = dict(os.environ, PYTHONHASHSEED=seed)
        out = subprocess.check_output(
            [sys.executable, "-c", 'print(hash("spam"), hash(12345))'],
            env=env,
            text=True,
        )
        return tuple(map(int, out.split()))

    h1, i1 = probe("1")
    h2, i2 = probe("2")
    h3, _ = probe("1")
    assert h1 != h2, "строки должны солироваться"
    assert h1 == h3, "с одинаковым seed хеш строки должен совпадать"
    assert i1 == i2 == 12345, "числа не солируются"
    print("ok   seed: hash(str) меняется, hash(int) стабилен")
    print("SMOKE OK")


if __name__ == "__main__":
    main()
