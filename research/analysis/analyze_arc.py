#!/usr/bin/env python3
"""1つの原稿(.txt)から感情の起伏を計算し、CSV と PNG を出力する CLI。

使い方:
  python3 -I analyze_arc.py 原稿.txt --lexicon lexicon/labMT2english.txt --out out/
  python3 -I analyze_arc.py 原稿.txt --method vader --out out/

辞書の入手(ライセンス不明のためリポジトリには含めない):
  pip download labMTsimple --no-deps --no-binary :all: -d tmp && tar xzf tmp/labMTsimple-*.tar.gz -C tmp
  cp tmp/labMTsimple-*/labMTsimple/data/LabMT/labMT2english.txt lexicon/

出力: <out>/<名前>_arc.csv (位置%, 感情価), <out>/<名前>_arc.png
読み方: 縦軸は「語の平均幸福度」であり、読者の感情そのものではない。
        基準曲線との相関(nearest_template)は目安で、型に分類する根拠にはならない。
"""
import argparse
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import arclib as A  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("text", type=Path)
    ap.add_argument("--method", choices=["labmt", "vader"], default="labmt")
    ap.add_argument("--lexicon", type=Path, default=Path(__file__).parent / "lexicon" / "labMT2english.txt")
    ap.add_argument("--window", type=int, default=10000, help="labMT の窓幅(語)。短い原稿は小さくする")
    ap.add_argument("--points", type=int, default=200)
    ap.add_argument("--no-strip", action="store_true", help="Gutenberg ヘッダ除去をしない(自分の原稿では指定)")
    ap.add_argument("--out", type=Path, default=Path("out"))
    a = ap.parse_args()

    text = a.text.read_text(encoding="utf-8", errors="replace")
    if not a.no_strip:
        text = A.strip_gutenberg(text)
    toks = A.tokenize(text)
    if a.method == "labmt":
        arc = A.labmt_arc(toks, A.load_labmt(a.lexicon), a.window, a.points)
    else:
        arc = A.vader_arc(text, a.points)
    name = a.text.stem
    a.out.mkdir(parents=True, exist_ok=True)
    with open(a.out / f"{name}_arc.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["position_pct", "valence"])
        for p, v in zip(np.linspace(0, 100, a.points), arc):
            w.writerow([f"{p:.2f}", f"{v:.5f}"])
    best, r, cors = A.nearest_template(np.nan_to_num(arc, nan=np.nanmean(arc)))
    print(f"{name}: {len(toks)} 語, 方法={a.method}")
    print(f"最も近い基準曲線: {best} (相関 {r:.2f})")
    for k, v in sorted(cors.items(), key=lambda kv: -kv[1]):
        print(f"  {k:32s} {v:+.2f}")
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7, 3))
        ax.plot(np.linspace(0, 100, a.points), arc, lw=1.5)
        ax.set_xlabel("position in text (%)")
        ax.set_ylabel("valence")
        ax.set_title(name)
        fig.tight_layout()
        fig.savefig(a.out / f"{name}_arc.png", dpi=120)
    except ImportError:
        print("matplotlib が無いので PNG は省略")


if __name__ == "__main__":
    main()
