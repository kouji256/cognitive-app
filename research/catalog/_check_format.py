#!/usr/bin/env python3
"""catalog/*.md の形式チェック。使い方: python3 -I _check_format.py [ディレクトリ]

指定の形式（--- で挟み、10項目が決まった順序で並ぶ）を満たすか、
階層の値、確信度ラベル、出典URLの有無を検査する。index.md と _*.py は対象外。
"""
import re
import sys
from pathlib import Path

KEYS = ["名前", "階層", "定義", "効く仕組み", "使われた事例", "効果の証拠", "効きにくい条件・反例", "長編シリーズでの注意点", "関連する技法", "出典"]
LEVELS = ["ミクロ（場面）", "メソ（章・編）", "マクロ（巻・シリーズ全体）"]
LABEL_RE = re.compile(r"\[(データ|経験則|通説)[^\]]*\]")  # 「[データ（小標本）]」のような修飾つきも可


def check(p: Path) -> list[str]:
    errs = []
    lines = p.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        errs.append("先頭が --- でない")
    if len(lines) < 2 or lines[-1].strip() != "---":
        errs.append("末尾が --- でない")
    body = "\n".join(lines[1:-1])
    pos = []
    for k in KEYS:
        m = re.search(rf"^{re.escape(k)}：", body, re.M)
        if not m:
            errs.append(f"項目なし: {k}")
        else:
            pos.append(m.start())
    if pos != sorted(pos):
        errs.append("項目の順序が違う")
    m = re.search(r"^階層：(.*)$", body, re.M)
    if m and m.group(1).strip() not in LEVELS:
        errs.append(f"階層の値が不正: {m.group(1).strip()}")
    ev = re.search(r"^効果の証拠：(.*?)(?=^効きにくい条件・反例：)", body, re.M | re.S)
    if ev and not LABEL_RE.search(ev.group(1)):
        errs.append("効果の証拠に確信度ラベルがない")
    src = re.search(r"^出典：(.*)$", body, re.M | re.S)
    if src and "http" not in src.group(1):
        errs.append("出典にURLがない")
    pref = {"ミクロ（場面）": "micro_", "メソ（章・編）": "meso_", "マクロ（巻・シリーズ全体）": "macro_"}
    if m and m.group(1).strip() in pref and not p.name.startswith(pref[m.group(1).strip()]):
        errs.append("ファイル名の接頭辞が階層と合わない")
    return errs


def main() -> None:
    d = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
    files = sorted(f for f in d.glob("*.md") if f.name != "index.md")
    bad = 0
    for f in files:
        e = check(f)
        if e:
            bad += 1
            print(f"NG {f.name}: " + " / ".join(e))
    print(f"{len(files)} ファイル中 NG {bad}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
