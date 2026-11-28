# 進捗ログ（再開用）

**再開手順**: このファイルの「次にやること」を上から実行する。完了したら「完了」に移し、日時を付ける。コミットは小まめに（`git log` が真実の記録）。プッシュは 403 で失敗中（Claude GitHub App 未導入）。成功するまで各段階の終わりに再試行する。

## 運用ルール（ユーザー指示 2026-11-27）
- 朝まで無人。質問で止まらない。迷ったら妥当な方を選び `decisions.md` に理由を記録。
- 確信度ラベル・出典URL・本文非複製・因果を主張しない、は不変。

## 完了
- [2026-11-27] 段階A: README / frameworks.md / evidence.md（コミット d6bce96、未プッシュ）

- [2026-11-27] 環境確認: gutenberg.org/IMDb/Goodreads等は403。raw.githubusercontent.com, pypi は可。→ D-07
- [2026-11-27] 段階C 一次完了: analysis/ (arclib, analyze_arc, fetch_gutenberg, run_validation, results.md)。39作。上位3モードは再現、6型は確認できず。

- [2026-11-27] 段階B 進行中: works/ に mistborn, stormlight, asoiaf, wheel-of-time（_TEMPLATE.md あり）。残り: harry-potter, broken-earth, earthsea, farseer, jonathan-strange, kingkiller, moribito, juuni-kokki, fma, hxh, kimetsu + 比較(breaking-bad, got-s8, yakusoku-no-neverland)。作品は1ファイルずつ書いてコミット。

- [2026-11-27] 段階B ほぼ完了: works/ 17ファイル(mistborn, stormlight, asoiaf, wheel-of-time, harry-potter, broken-earth, earthsea, farseer, jonathan-strange, kingkiller, moribito, juuni-kokki, hxh, kimetsu, fma, breaking-bad, got-season8)。data/ に掲載順CSV・IMDb・Goodreads・レビュー語。未着手: yakusoku-no-neverland(D-11)。

- [2026-11-27] 段階D 進行中: catalog/ に10個(micro6, meso4)。形式チェック: `python3 -I research/catalog/_check_format.py`。技法計画は frameworks.md §3 を31個に再編: 残り meso: expand-not-add, progress-types, doubt-before-payoff, ten-turn, revelation-chain, pov-rotation-split, rule-as-arc-topic / macro: ppp-long-term, convergence-finale, heros-journey-stages, beat-sheet-positions, lack-and-recovery, emotional-arc-shapes, volume-and-series-two-layers, trilogy-as-three-acts, slow-burn-conditions, publication-gap-and-split, mid-series-slump, theme-shift-mid-series, alternating-protagonists, final-volume-structure-change。生成スクリプトは scratchpad の gen.py (W関数)。

- [2026-11-27] 段階D 完了: catalog/ 31技法(形式チェックOK)・index.md・checklist.md。

- [2026-11-28] メソ層 段階1 完了: data/arc_reception.csv（7作品・49編・69行）/.md、catalog に meso 3技法追加（計34）、checklist B-4 追加。段階2（ハガレン・進撃・ベルセルク・呪術・チェンソー・約ネバの票数データ）は未着手。push はApp導入後に成功。

## 次にやること（任意・余力）
1. **push**: `git push -u origin claude/narrative-structure-catalog-rv9rne` が403。Claude GitHub App の導入／再接続後に再試行。それまではコンテナ内のコミットのみ。
2. works/ に yakusoku-no-neverland.md（ジャジャン研の掲載順を取得して data/ に追加）、ハガレンの編の構成表、Winter's Heart の Goodreads 数値、読書メーター・Goodreads の数値が未取得の作品（moribito, juuni-kokki, kimetsu, broken-earth, farseer）の補完。
3. 段階Cの追試（標本を n≈100 に増やす。GITenberg の取得リストを拡張）と、日本語対応（oseti）。
4. 書籍本文を読めていない理論（Truby, McKee, Snyder, 大塚, 新城）の一次確認。
5. catalog の各技法の「使われた事例」に、章・話単位の節目の位置を追加（現在は巻・編単位）。

## 2026-11-28 段階2（メソ・編の読者評価）完了
- `data/arc_reception.csv` に BLEACH（編ランキング）と HxH(2011アニメ)の IMDb 各話評価の編平均を追加。計9作品。分析は `data/arc_reception.md` §6。
- 取得不能: ハガレン・進撃・ベルセルク・呪術廻戦・NARUTO・ドラゴンボール・約ネバの編単位の投票（D-15）。
- 次: ミクロ層（「アツい場面」）の調査。ユーザーの確認待ちのスコープ質問5点が残っている。
