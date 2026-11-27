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

## 次にやること
1. (任意・余力) 段階Cの追試: GITenberg から標本を増やして n≈100 で再実行
2. 段階B: works/ と data/（Parallel web_search/web_fetch を使う。Goodreads等のサイト直接取得は不可、検索抜粋と Wikipedia 等の fetch 経由）
3. 段階D: catalog/ → index.md → checklist.md
4. 各段階の終わりに git push を再試行（403が続く場合は記録のみ）

## 備考（push）
- `git push` は403。ただし GitHub MCP(`mcp__github__*`)は読み取り可。リモートに作業ブランチは未作成(main のみ)。最後の手段: `create_branch` → `push_files` でテキストを上げる(PNGは不可)。段階Dの終わりにやる。
