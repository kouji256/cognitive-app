#!/usr/bin/env python3
"""手順5: Gutenberg の長編で感情の起伏を計算し、Reagan et al. 2016 の「基本形」が再現するかを確かめる。

やること(すべて 1 本のスクリプトで再実行できる):
  1. corpus/ の本を Reagan の条件(英語、1万〜20万語)で絞る
  2. labMT で 200 点の感情の起伏を作る(窓 1 万語)
  3. SVD で基本モードを出し、でたらめ版(語順シャッフル)と比べる
  4. Ward 法の階層クラスタリング(k=6)で型を出す
  5. 6 つの基準曲線への最近傍(目安)を各作品に付ける
  6. 頑健性: 窓幅 5000/20000、VADER、ランダム半分割
結果は results/ に CSV・JSON、figures/ に PNG。解釈は results.md に手で書く。
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import arclib as A  # noqa: E402

RNG = np.random.default_rng(20261127)
OUT = HERE / "results"
FIG = HERE / "figures"
OUT.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)

lex = A.load_labmt(HERE / "lexicon" / "labMT2english.txt")

# ---------- 1. 読み込みと絞り込み ----------
books = []
with open(HERE / "corpus_manifest.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        p = HERE / "corpus" / f"{r['gutenberg_id']}.txt"
        if r["repo"] == "FAILED" or not p.exists():
            continue
        raw = p.read_text(encoding="utf-8", errors="replace")
        text = A.strip_gutenberg(raw) if r["repo"] != "nltk_data" else raw
        toks = A.tokenize(text)
        books.append({**r, "text": text, "tokens": toks, "n_words": len(toks)})
print(f"取得済み {len(books)} 作")
excluded = [b for b in books if not (10000 <= b["n_words"] <= 200000)]
books = [b for b in books if 10000 <= b["n_words"] <= 200000]
print(f"Reagan の語数条件(1万〜20万語)で {len(books)} 作。除外: {[(b['title'], b['n_words']) for b in excluded]}")


def arcs_for(window, tok_key="tokens"):
    return np.array([A.labmt_arc(b[tok_key], lex, window) for b in books])


def clean(M):
    M = M.copy()
    for i in range(len(M)):
        m = np.nanmean(M[i])
        M[i] = np.where(np.isnan(M[i]), m, M[i])
    return M


def svd_modes(M, k=6):
    Mc = M - M.mean(axis=1, keepdims=True)
    U, S, Vt = np.linalg.svd(Mc, full_matrices=False)
    var = S**2 / np.sum(S**2)
    return Vt[:k], S[:k], var[:k], U[:, :k] * S[:k], Mc


def best_template_signed(vec):
    """モード(符号は任意)を 6 基準曲線と比較し、|相関| 最大の曲線と符号を返す。"""
    z = A.zscore(vec)
    best = None
    for name, tpl in A.TEMPLATES.items():
        c = float(np.corrcoef(z, A.zscore(tpl))[0, 1])
        if best is None or abs(c) > abs(best[1]):
            best = (name, c)
    return best


# ---------- 2-3. 基本設定: SVD と null ----------
A10 = clean(arcs_for(10000))
modes, S, var, W, Mc = svd_modes(A10)
mode_rows = []
for i in range(6):
    name, c = best_template_signed(modes[i])
    mode_rows.append({"mode": i + 1, "var_explained": float(var[i]), "closest_template": name, "signed_corr": c})
print("SVD 上位6モード:", [(r["mode"], round(r["var_explained"], 3), r["closest_template"], round(r["signed_corr"], 2)) for r in mode_rows])

# null: 各本の語順をシャッフル(語の出現頻度は同じ、順序だけ破壊)
for b in books:
    t = list(b["tokens"])
    RNG.shuffle(t)
    b["null_tokens"] = t
Anull = clean(arcs_for(10000, "null_tokens"))
_, Snull, varnull, _, _ = svd_modes(Anull)
amp_real = float(np.mean(np.nanstd(A10, axis=1)))
amp_null = float(np.mean(np.nanstd(Anull, axis=1)))
print(f"起伏の標準偏差(平均): 実 {amp_real:.3f} / null {amp_null:.3f}")
print("top6 var 合計: 実", round(float(var.sum()), 3), " null", round(float(varnull.sum()), 3))

# ---------- 4. 階層クラスタリング ----------
from scipy.cluster.hierarchy import fcluster, linkage  # noqa: E402

Z = linkage(Mc, method="ward")
labels = fcluster(Z, 6, criterion="maxclust")
clu_rows = []
for k in sorted(set(labels)):
    idx = np.where(labels == k)[0]
    cen = Mc[idx].mean(axis=0)
    name, c = best_template_signed(cen)
    clu_rows.append({"cluster": int(k), "size": int(len(idx)), "closest_template": name, "signed_corr": c,
                     "amplitude_sd": float(cen.std()), "members": [books[i]["title"] for i in idx]})
Znull = linkage(Anull - Anull.mean(axis=1, keepdims=True), method="ward")

# ---------- 5. 作品ごとの最近傍 ----------
book_rows = []
for i, b in enumerate(books):
    name, r, cors = A.nearest_template(A10[i])
    book_rows.append({"gutenberg_id": b["gutenberg_id"], "title": b["title"], "kind": b["kind"], "n_words": b["n_words"],
                      "nearest_template": name, "corr": round(r, 3), "svd_mode1": round(float(W[i, 0]), 3),
                      "cluster": int(labels[i]), "arc_sd": round(float(np.std(A10[i])), 4)})
with open(OUT / "books.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(book_rows[0].keys()))
    w.writeheader()
    w.writerows(book_rows)
np.savetxt(OUT / "arcs_labmt_w10000.csv", A10, delimiter=",", fmt="%.5f")

# ---------- 6. 頑健性 ----------
def match_modes(Ma, Mb, k=4):
    out = []
    for i in range(k):
        out.append(float(max(abs(np.corrcoef(A.zscore(Ma[i]), A.zscore(Mb[j]))[0, 1]) for j in range(6))))
    return out

rob = {}
for w in (5000, 20000):
    Mw = clean(arcs_for(w))
    rob[f"window_{w}"] = match_modes(modes, svd_modes(Mw)[0])
print("窓幅の違いでのモード一致(上位4):", rob)

Av = clean(np.array([A.vader_arc(b["text"]) for b in books]))
rob["vader"] = match_modes(modes, svd_modes(Av)[0])
print("VADER とのモード一致(上位4):", rob["vader"])

halves = []
for _ in range(30):
    perm = RNG.permutation(len(books))
    h1, h2 = perm[: len(books) // 2], perm[len(books) // 2:]
    m1 = svd_modes(A10[h1])[0]
    m2 = svd_modes(A10[h2])[0]
    halves.append(match_modes(m1, m2))
rob["split_half_mean_top4"] = np.mean(halves, axis=0).tolist()
rob["split_half_min_top4"] = np.min(halves, axis=0).tolist()
print("半分割(30回)のモード一致 平均:", np.round(rob["split_half_mean_top4"], 2), " 最小:", np.round(rob["split_half_min_top4"], 2))

# ---------- 保存 ----------
summary = {"n_books": len(books), "excluded": [(b["title"], b["n_words"]) for b in excluded],
           "svd": mode_rows, "var_top6_real": float(var.sum()), "var_top6_null": float(varnull.sum()),
           "amp_real": amp_real, "amp_null": amp_null, "clusters": clu_rows, "robustness": rob,
           "ward_final_linkage_real": float(Z[-1, 2]), "ward_final_linkage_null": float(Znull[-1, 2]),
           "template_counts": {k: sum(1 for r in book_rows if r["nearest_template"] == k) for k in A.TEMPLATES}}
(OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

# ---------- 図 ----------
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

x = np.linspace(0, 100, 200)
fig, axs = plt.subplots(2, 3, figsize=(11, 5), sharex=True)
for i, ax in enumerate(axs.ravel()):
    ax.plot(x, modes[i], lw=1.8)
    ax.axhline(0, c="gray", lw=0.5)
    ax.set_title(f"SVD mode {i+1}  ({var[i]*100:.1f}% var)\n~ {mode_rows[i]['closest_template']} ({mode_rows[i]['signed_corr']:+.2f})", fontsize=8)
fig.supxlabel("position in text (%)")
fig.tight_layout()
fig.savefig(FIG / "svd_modes.png", dpi=130)
plt.close(fig)

fig, axs = plt.subplots(2, 3, figsize=(11, 5), sharex=True)
for ax, r in zip(axs.ravel(), clu_rows):
    idx = np.where(labels == r["cluster"])[0]
    for i in idx:
        ax.plot(x, Mc[i], c="gray", lw=0.4, alpha=0.5)
    ax.plot(x, Mc[idx].mean(axis=0), c="C3", lw=2)
    ax.set_title(f"cluster {r['cluster']} n={r['size']}\n~ {r['closest_template']} ({r['signed_corr']:+.2f})", fontsize=8)
fig.supxlabel("position in text (%)")
fig.tight_layout()
fig.savefig(FIG / "ward_clusters.png", dpi=130)
plt.close(fig)

deep = [(i, b) for i, b in enumerate(books) if b["kind"] == "deep"]
fig, axs = plt.subplots(1, len(deep), figsize=(3.2 * len(deep), 3), sharey=False)
for ax, (i, b) in zip(np.atleast_1d(axs), deep):
    ax.plot(x, A10[i], lw=1.5)
    ax.set_title(f"{b['title'][:28]}\n~ {book_rows[i]['nearest_template']} ({book_rows[i]['corr']:+.2f})", fontsize=7)
fig.tight_layout()
fig.savefig(FIG / "deep5_arcs.png", dpi=130)
plt.close(fig)
print("done")
