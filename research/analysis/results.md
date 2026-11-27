# 手順5: Gutenberg での感情の起伏の検証結果

実行日: 2026-11-27 ／ 再現: `python3 -I fetch_gutenberg.py && python3 -I run_validation.py`
（辞書の入手方法は `analyze_arc.py` の冒頭に記載。数値は `results/summary.json`、作品別は `results/books.csv`、図は `figures/`）

## 結論（先に）

| 問い | 結果 | 確信度 |
|---|---|---|
| 感情の起伏に、でたらめ版を超える構造があるか | **ある**。起伏の振れ幅は実際の本 SD≈0.076、語順シャッフル版 SD≈0.027（約2.8倍）。ただし上位6モードの分散比は実 0.82 / null 0.72 と差が小さい（後述） | [データ]（本検証、39作） |
| 上位モードが Reagan らの基本形に似るか | **上位3モードは似る**: モード1=単調な上昇（rise/fall の軸、分散26.5%）、モード2=下降後の回復（符号を反転すれば fall-rise-fall 系、21.7%）、モード3=山→谷→山（11.3%）。**モード4〜6は不規則で基準曲線に一致しない**（|相関| 0.1〜0.43） | [データ] |
| 「6つの型」が再現するか | **本検証の規模では再現を確認できない**。Ward 法 k=6 のクラスタ人数は 12/12/6/4/3/2 と偏り、型の分離として読めない | [データ]（ただし n=39 で検出力が低い） |
| 結果は頑健か | 上位3モードは窓幅を変えても保たれる(5000語 0.80〜0.88、2万語 0.84〜0.92)。VADER とは第1モードのみ一致(0.87)。**ランダム半分割(30回)ではモード3以降が不安定**(平均 0.52、最小 0.39) | [データ] |

**言えること**: 古典英語長編の感情の起伏の「いちばん大きな成分」は、「全体としてどちらへ向かうか（上昇／下降）」と「中盤の谷」で、これは Reagan らの SVD の上位モードと整合する。
**言えないこと**: 「6つの型に分かれる」「その型が評価を生む」。Reagan の元データは約1,300作で、本検証の39作の30倍以上。4番目以降のモードは、本検証では標本に依存して形が変わった。これは Reagan の原著者自身が再現ノートで述べている「SVD の基本形は頑健だが k=6 の分割は頑健でない」という指摘（`../evidence.md` 参照）と矛盾しない。

## 条件

- **コーパス**: GITenberg（GitHub 上の Gutenberg 本文）から 46 作＋NLTK から Alice（計47作）。Reagan の語数条件（1万〜20万語）で **39作**に絞った。除外（20万語超）: Moby Dick、David Copperfield、Vanity Fair、Middlemarch、Monte Cristo、Three Musketeers、War and Peace、Crime and Punishment。取得できなかった7作（King Solomon's Mines、Les Misérables、Gulliver、Tess、Phantastes、Around the World、※Alice は別経路で補完）は `corpus_manifest.csv` に FAILED と記録。
- **取得経路**: `www.gutenberg.org` と IMDb データセットは本セッションのネットワーク許可がなく到達不可（403）。判断は `../decisions.md` の D-07。
- **辞書**: labMT（3,731語、中立語 4<happs<6 を除外）。窓は1万語、200点。Reagan 論文と同系統だが、トークナイザと Gutenberg 版の違いで数値は一致しない。
- **基準曲線**: Reagan の記述（rise / fall / fall-rise / rise-fall / rise-fall-rise / fall-rise-fall）から私が作った単純な曲線（`arclib.TEMPLATES`）。論文のモード形状そのものではない。
- **null**: 各本の語順をシャッフル。窓が重なるため、null の起伏も低周波に偏り、上位モードの分散比が高く出る。**分散比だけでは「構造がある」の根拠にならない**（振れ幅の差と合わせて見る）。

## 詳しく見る5作（目安）

基準曲線との最近傍は**目安**で、「この作品はこの型」という分類ではない。5作中、相関が 0.6 を超えたのは2作のみ。

| 作品 | 最近傍の基準曲線 | 相関 | 一言 |
|---|---|---|---|
| Frankenstein | fall-rise-fall (Oedipus) | 0.63 | 終盤の暗転。Reagan でも tragedy 系が想定される作品だが、本検証はそこまで言えない |
| Pride and Prejudice | rise-fall-rise (Cinderella) | 0.41 | 基準との一致は弱い |
| Great Expectations | rise-fall (Icarus) | 0.56 | 中程度 |
| Dracula | fall-rise (Man in a hole) | 0.34 | 弱い。複数の山があり単純形に当てはまらない |
| The Wonderful Wizard of Oz | rise-fall-rise (Cinderella) | 0.78 | 基準との一致が最も高い |

他のファンタジー: Alice → rise 0.65、Peter Pan → fall 0.62、Jungle Book → rise 0.73。

## 限界

1. **標本が小さい**（39作）。モード4以降とクラスタの結果は標本依存。
2. **古典・英語・翻訳に偏る**。現代の長編ファンタジー（シリーズ）の代表ではない。
3. **辞書法の限界**: 文脈（否定・皮肉・多義）を扱えない。VADER との一致は第1モードだけで、**辞書を替えると中盤以降の形が変わる**（`summary.json` の robustness）。
4. **窓が重なる**ため、隣り合う点が強く相関し、見かけの滑らかさが生じる。
5. 「感情価」は語の平均幸福度であって、読者の感情ではない。
6. **シリーズ全体（複数巻）の起伏は検証していない**。巻ごとに計算して並べることはできるが、現代作は著作権のため本文を扱えない（自分の原稿には `analyze_arc.py` を使える）。

## 自分の原稿への使い方

```
python3 -I analyze_arc.py 原稿.txt --no-strip --lexicon lexicon/labMT2english.txt --out out/
```
- 長編全体を1本で出す。巻ごとに別ファイルにして比べると、巻ごとの起伏とシリーズ全体の傾向を見られる。
- **英語の原稿向け**。日本語は labMT が使えない（D-05）。日本語版は未対応。
- 出力の読み方: 起伏は「語の平均幸福度」の近似。基準曲線との相関は目安であり、構造の良否の判定には使わない。
