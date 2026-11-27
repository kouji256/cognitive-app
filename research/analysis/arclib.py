"""感情の起伏(emotional arc)を計算する共通ライブラリ。

Reagan et al. 2016 (EPJ Data Science 5:31) の方法に準拠した簡易再実装:
  - 本文をトークン化し、labMT 辞書(語ごとの幸福度 happs, 1-9)で窓ごとの平均感情価を求める
  - 窓は 10,000 語を既定とし、本文の先頭から末尾まで等間隔に n_points 個スライドさせる
  - 中立語(4 < happs < 6)は除外する(論文と同様のストップワード処理)
自分の原稿にもそのまま使えるよう、外部依存は numpy のみ(VADER 版は vaderSentiment が必要)。

注意: 辞書法は文脈(否定・皮肉・多義)を扱えない。1万語窓は場面より粗い。
      これは「大域的な感情の起伏の近似」であって、読者体験の測定ではない。
"""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np

TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z']*")
START_RE = re.compile(r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*", re.I | re.S)
END_RE = re.compile(r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK", re.I)


def strip_gutenberg(text: str) -> str:
    """Project Gutenberg の前書き・ライセンス部を除く。マーカーが無ければそのまま返す。"""
    m = START_RE.search(text)
    if m:
        text = text[m.end():]
    e = END_RE.search(text)
    if e:
        text = text[: e.start()]
    return text


def tokenize(text: str) -> list[str]:
    return [t.lower() for t in TOKEN_RE.findall(text)]


def load_labmt(path: str | Path, stop: tuple[float, float] = (4.0, 6.0)) -> dict[str, float]:
    """labMT2english.txt (タブ区切り: word, rank, happs, ...) を読み、中立語を除いた辞書を返す。"""
    lex: dict[str, float] = {}
    with open(path, encoding="utf-8") as f:
        next(f)  # header
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 3:
                continue
            h = float(parts[2])
            if stop[0] < h < stop[1]:
                continue
            lex[parts[0]] = h
    return lex


def window_arc(values: np.ndarray, counts: np.ndarray, window: int, n_points: int) -> np.ndarray:
    """語ごとの(値, 辞書ヒット=1/0)から、窓平均の時系列を n_points 点で返す。"""
    n = len(values)
    if n < window:
        window = max(n // 2, 1)
    cv = np.concatenate([[0.0], np.cumsum(values)])
    cc = np.concatenate([[0.0], np.cumsum(counts)])
    starts = np.linspace(0, n - window, n_points).astype(int)
    num = cv[starts + window] - cv[starts]
    den = cc[starts + window] - cc[starts]
    out = np.full(n_points, np.nan)
    ok = den > 0
    out[ok] = num[ok] / den[ok]
    return out


def labmt_arc(tokens: list[str], lex: dict[str, float], window: int = 10000, n_points: int = 200) -> np.ndarray:
    vals = np.array([lex.get(t, 0.0) for t in tokens], dtype=float)
    hit = np.array([1.0 if t in lex else 0.0 for t in tokens], dtype=float)
    return window_arc(vals, hit, window, n_points)


def vader_arc(text: str, n_points: int = 200, window_frac: float = 0.1) -> np.ndarray:
    """文単位の VADER 複合スコアを窓平均した時系列(辞書法の比較用)。"""
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

    sia = SentimentIntensityAnalyzer()
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", text)) if len(s.strip()) > 3]
    comp = np.array([sia.polarity_scores(s)["compound"] for s in sents])
    ones = np.ones_like(comp)
    return window_arc(comp, ones, max(int(len(comp) * window_frac), 1), n_points)


def zscore(a: np.ndarray) -> np.ndarray:
    a = np.asarray(a, dtype=float)
    sd = a.std()
    return (a - a.mean()) / sd if sd > 0 else a - a.mean()


# --- 6 つの理想形(Reagan らの記述に基づく単純な基準曲線。論文のモード形状そのものではない) ---
_T = np.linspace(0, 1, 200)
TEMPLATES = {
    "Rags to riches (rise)": _T,
    "Tragedy (fall)": -_T,
    "Man in a hole (fall-rise)": -np.sin(np.pi * _T),
    "Icarus (rise-fall)": np.sin(np.pi * _T),
    "Cinderella (rise-fall-rise)": -np.cos(3 * np.pi * _T),
    "Oedipus (fall-rise-fall)": np.cos(3 * np.pi * _T),
}


def nearest_template(arc: np.ndarray) -> tuple[str, float, dict[str, float]]:
    """z 化した起伏と6基準曲線の相関を返す(最大相関の名前、その値、全相関)。"""
    z = zscore(arc)
    cors = {k: float(np.corrcoef(z, zscore(v))[0, 1]) for k, v in TEMPLATES.items()}
    best = max(cors, key=cors.get)
    return best, cors[best], cors
