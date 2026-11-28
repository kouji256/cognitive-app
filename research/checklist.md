# 構想の点検表（手順7）

ハードマジック・ファンタジー大長編（シリーズ）の構想を、`catalog/` の技法から質問に落としたもの。**目的は構成の正誤の判定ではなく、見落としの発見**。各質問に、根拠の種類（[確信度](README.md)）と該当する技法を付けた。確信度が [経験則]・[通説] の質問は「実作者の経験則であり、検証された規則ではない」ことを前提に、自分の作品の条件に照らして採否を決める。
**因果は主張しない**: 「Yes になるべき」という意味ではなく、「Yes か No かを自分で把握しているか」を問う。No でも、理由があれば問題ない（反例は各技法ファイルの「効きにくい条件・反例」）。

使い方: 構想ごと（シリーズ全体 → 巻 → 章・編 → 場面）に上から答え、答えられない質問に印を付ける。答えられない質問が多い階層が、設計が薄い階層。

---

## A. マクロ（巻・シリーズ全体）

### A-1 約束と回収
1. **シリーズ全体で読者に立てた約束（トーン・人物の弧・筋）を、一覧にできるか。** 各約束に、回収する巻を決めているか。（[経験則] [ppp-long-term](catalog/macro_ppp-long-term.md)）
2. **第1巻で立てた約束の中に、最終巻まで残るものはいくつあるか。** 多すぎないか（約束の台帳が長いほど、刊行間隔が延びたときに失われやすい）。（[経験則] ppp-long-term、[データ（記述統計）] [publication-gap-and-split](catalog/macro_publication-gap-and-split.md)）
3. **最終巻の回収は、約束の強さに見合うか。** 見合わない約束はないか。（[経験則] [doubt-before-payoff](catalog/meso_doubt-before-payoff.md)、[final-volume-structure-change](catalog/macro_final-volume-structure-change.md)）
4. **最終巻で構造（章立て・視点配分・話数）を変える予定はあるか。** ある場合、回収に必要な頁数を見積もったか。（[データ（記述統計）] final-volume-structure-change）

### A-2 階層の設計
5. **各巻は単独でも満足できる起承結を持つか。** 持たない場合、その理由（群像型、連続した一つの物語）を言えるか。（[経験則] [volume-and-series-two-layers](catalog/macro_volume-and-series-two-layers.md)）
6. **三部作・五部作など、まとまりごとに幕の役割（導入／持続と深化／総決算）を割り当てているか。** 中間巻の役割を一言で言えるか。（[経験則] [trilogy-as-three-acts](catalog/macro_trilogy-as-three-acts.md)）
7. **シリーズ全体で、感情の起伏（巻ごとの山と谷）を一度並べて見たか。** 全巻が同じ形になっていないか。（[データ（限定）] [emotional-arc-shapes](catalog/macro_emotional-arc-shapes.md)。`analysis/analyze_arc.py` で巻ごとに計算できる）
8. **ビート表（Save the Cat など）に当てはめる場合、各巻の中点・危機・クライマックスの位置を確認したか。** 当てはめない場合は、代わりの節目の置き方を決めているか。（[経験則] [beat-sheet-positions](catalog/macro_beat-sheet-positions.md)）

### A-3 中盤とスローバーン
9. **シリーズの中盤の巻（全体の3〜7割にあたる巻）に、その巻だけで閉じる筋・引き・山場はあるか。**（[データ（記述統計）] [mid-series-slump](catalog/macro_mid-series-slump.md)）
10. **中盤で新しい約束・視点・要素を増やしていないか。** 増やすなら、同じ巻で何を閉じるか。（[経験則] [expand-not-add](catalog/meso_expand-not-add.md)）
11. **遅い展開を意図している場合、筋の代わりに推進力を担うもの（人物の内面・語りの声・世界の質感）を言えるか。** それが何巻続いても読者に報酬を与え続けるか。（[通説] [slow-burn-conditions](catalog/macro_slow-burn-conditions.md)）
12. **視点人物の数と、巻ごとの配分（不在の人物が出ないか）を表にしたか。** 一巻に一人も出ない主要人物はいないか。（[データ（記述統計）] [pov-rotation-split](catalog/meso_pov-rotation-split.md)）

### A-4 刊行・主題の転換
13. **刊行間隔が延びたとき、読者が約束の台帳を思い出せる仕組み（巻頭の要約・人物表・小さな再提示）はあるか。**（[データ（記述統計）] [publication-gap-and-split](catalog/macro_publication-gap-and-split.md)）
14. **巻の分割（原稿が長くなったときの切り方）の方針を決めているか。** 時間で切るか、地理・視点で切るか。（[通説] publication-gap-and-split）
15. **途中で主題・文体を変える予定がある場合、第1巻の約束にその可能性を含めているか。**（[通説] [theme-shift-mid-series](catalog/macro_theme-shift-mid-series.md)、[tone-promise-opening](catalog/micro_tone-promise-opening.md)）
16. **主人公・舞台・縮尺を巻ごとに替える場合、シリーズ全体の主筋を示す転換点を序盤に置いたか。**（[経験則] [alternating-protagonists](catalog/macro_alternating-protagonists.md)）
17. **人物の欠落（何が欠けているか）と、その回復の見通しを、シリーズの冒頭で言えるか。** 回復しない結末なら、その代わりの終点は何か。（[経験則] [lack-and-recovery](catalog/macro_lack-and-recovery.md)）

## B. メソ（章・編）

### B-1 筋・スレッドの管理
18. **今書いている編（章のまとまり）は、MICE のどのスレッド（場所・問い・人物・出来事）で進んでいるか。** 開いているスレッドの一覧と、閉じる順序を持っているか。（[経験則] [mice-nesting](catalog/meso_mice-nesting.md)）
19. **中盤で閉じている筋はあるか。** 中盤の葛藤の種類と、結末で閉じるものが一致しているか。（[経験則] [middle-diagnosis](catalog/meso_middle-diagnosis.md)）
20. **各編に、「この失敗で何が分かるか」と答えられる失敗があるか。** 失敗が毎回、人物の限界・敵の強さ・知識の欠落のどれかを明らかにしているか。（[経験則] [try-fail-cycle](catalog/meso_try-fail-cycle.md)）
21. **複数の筋が並行しているとき、各筋が同じ巻で何を進めるか決めているか。**（[データ（記述統計）] pov-rotation-split、[経験則] try-fail-cycle）

### B-2 進展と回収
22. **各編の進展は、情報・関係・技能のどれか。** 一つの軸だけに偏っていないか。（[経験則] [progress-types](catalog/meso_progress-types.md)）
23. **回収の前に、読者が「回収されないかもしれない」と疑う場面があるか。**（[経験則] doubt-before-payoff）
24. **章ごとに、人物の欲求・動機が変わる啓示と決断があるか（なくても、代わりの転換があるか）。**（[経験則] [revelation-chain](catalog/meso_revelation-chain.md)、[ten-turn](catalog/meso_ten-turn.md)）

### B-3 魔法の規則（ハードマジックの核）
25. **この編で使う魔法の規則は、それ以前に読者へ提示済みか。** 解決の鍵になる規則が、解決の直前に初めて出ていないか。（[経験則] [magic-understanding-vs-resolution](catalog/micro_magic-understanding-vs-resolution.md)）
26. **魔法の限界・弱点・代償は、人物の選択と結びついているか。** 限界を後の巻で追加していないか。（[経験則] [limits-costs](catalog/meso_limits-costs.md)）
27. **新しい能力・要素を足す前に、既存の規則の帰結（社会・経済・戦争への影響）を深めたか。**（[経験則] expand-not-add）
28. **魔法の規則の開示は、巻ごとの読者の理解の到達点として管理されているか。**（[経験則] magic-understanding-vs-resolution、expand-not-add）
29. **規則そのものを主題にする編（ゲームや試験のような）を置く予定はあるか。** あるなら、規則の説明で長くなりすぎないか。（[データ（小標本）] [rule-as-arc-topic](catalog/meso_rule-as-arc-topic.md)）

### B-4 編の山（読者アンケート由来。../data/arc_reception.md）
35. **編の山に置く人物（救出・別れ・死の対象）に、その編の前から読者が愛着を持つ期間を確保しているか。** 編単独で別れを置いても、愛着がなければ効かない可能性がある。（[データ（小標本）] [rescue-and-farewell](catalog/meso_rescue-and-farewell.md)）
36. **敵の背景（なぜ敵になったか）を描く編はあるか。** 最終敵の背景は、どの巻の約束として扱うか。（[データ（小標本）] [enemy-backstory](catalog/meso_enemy-backstory.md)）
37. **編ごとに形式・ルール・舞台を替える場合、シリーズ全体の軸（人物の弧・主筋）は別の階層で管理されているか。**（[データ（小標本）] [arc-format-variation](catalog/meso_arc-format-variation.md)）

## C. ミクロ（場面）

30. **場面の始まりと終わりで、人物の状況（価値）は変わっているか。** 変わらない場面は、説明のためだけに置いていないか。（[経験則] [value-turn](catalog/micro_value-turn.md)）
31. **直前に大きな破綻があった場面の次に、反応・板挟み・決断の続場面を置いているか。** その長さは、巻の速度の意図に合っているか。（[経験則] [scene-sequel](catalog/micro_scene-sequel.md)）
32. **人物の行動の結果は、期待と違うか。** 毎回「成功して問題が増える」か「失敗して悪化する」になっているか。（[経験則] [gap-escalation](catalog/micro_gap-escalation.md)、[yes-but-no-and](catalog/micro_yes-but-no-and.md)）
33. **冒頭の数場面で、その本が全体で提供する体験（トーン・緊張・ユーモア・世界の厳しさ）を示しているか。**（[経験則] tone-promise-opening）
34. **同じ時間帯・同じ事件を複数の視点から繰り返していないか。** 繰り返す場合、その理由と読者への報酬を言えるか。（[通説] [scene-sequel](catalog/micro_scene-sequel.md)、WoT 第10巻の例）

---

## D. 約束の台帳（A-1 用テンプレート）

| 約束（内容） | 種類（トーン／人物／筋／規則） | 立てた巻・場面 | 進展の巻 | 回収予定の巻 | 回収の形（疑念を作る位置） | 状態 |
|---|---|---|---|---|---|---|
| | | | | | | |

## E. スレッド一覧（B-1 用テンプレート。MICE）

| スレッド | 種類（M/I/C/E） | 開いた巻・章 | 閉じる予定 | 入れ子の順序（最初に開く→最後に閉じる） |
|---|---|---|---|---|
| | | | | |

## F. 巻ごとの一行（A-2〜A-3 用）

| 巻 | 巻内の起承結（一言） | 全体での役割（幕） | 中盤の巻なら、その巻だけで閉じるもの | 視点人物（不在は？） | 刊行予定（前巻との間隔） |
|---|---|---|---|---|---|
| | | | | | |

---

## この点検表の限界

- 質問の根拠は、ほとんどが実作者の経験則で、実証研究は感情の起伏・言語パターン・サスペンスの測定にとどまる（[evidence.md](evidence.md)）。
- 作品の事例（[works/](works/)）は傾向の記録で、評価の変動は宣伝・メディア展開・刊行間隔・作画や休載など複数の要因と同時に起きている。**どの質問も「効く」ことを保証しない**。
- 日本語の原稿では `analysis/analyze_arc.py` は動かない（labMT が英語辞書）。起伏の点検は手作業か、別の辞書の導入が必要（D-05）。
