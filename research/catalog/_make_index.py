#!/usr/bin/env python3
"""catalog/*.md から index.md（階層別一覧）を生成する。使い方: python3 -I _make_index.py"""
import re
from pathlib import Path

d = Path(__file__).parent
rows = {'ミクロ（場面）': [], 'メソ（章・編）': [], 'マクロ（巻・シリーズ全体）': []}
order = {'データ': 0, '経験則': 1, '通説': 2}
for f in sorted(d.glob('*_*.md')):
    if f.name.startswith('_'):
        continue
    t = f.read_text(encoding='utf-8')
    g = lambda k: re.search(rf'^{k}：(.*)$', t, re.M).group(1).strip()
    ev = re.search(r'^効果の証拠：(.*?)(?=^効きにくい条件・反例：)', t, re.M | re.S).group(1)
    labels = [(a, b) for a, b in re.findall(r'\[(データ|経験則|通説)([^\]]*)\]', ev) if not (a == 'データ' and b.startswith('なし'))]
    labels.sort(key=lambda x: order[x[0]])
    seen = []
    [seen.append(x) for x in labels if x not in seen]
    tags = ' '.join(f'[{a}{b}]' for a, b in seen[:3]) or '（根拠なし）'
    rows[g('階層')].append((f.name, g('名前'), g('定義').split('。')[0] + '。', tags))
n = sum(len(v) for v in rows.values())
out = ['# 技法カタログ 一覧', '',
       f'作成: 2026-11-27、更新: 2026-11-28 ／ {n}技法。各技法の形式は `_check_format.py` で検査済み。確信度は「その技法の効果を主張する根拠の種類」で、効果の強さではない（[../README.md](../README.md) の凡例）。',
       '複数ある場合は強い順（[データ]＞[経験則]＞[通説]）に最大3つ。**[データ（記述統計のみ）]や[データ（小標本）]は、Goodreads 平均や自選回答のアンケートの記述で、因果ではない**。「[データ]」を含む技法でも、実証が裏づけているのは多くの場合その一部で、効果そのものではない。', '']
for lv in rows:
    out += [f'## {lv}（{len(rows[lv])}）', '', '| 名前 | 1行の説明 | 確信度 |', '|---|---|---|']
    out += [f'| [{nm}]({fn}) | {one} | {tags} |' for fn, nm, one, tags in rows[lv]]
    out.append('')
out += ['## 読み方の注意', '',
        '- **実証研究がほぼ空白の領域**（約束と回収、MICE、try-fail、魔法の法則、Save the Cat の位置）は、[経験則]か[通説]のまま。作品の事例（`../works/`）と読者反応（`../data/`）は傾向の記録で、効果の証明ではない。',
        '- メソ層の「救出と別れ」「敵の背景」「編ごとの形式の変化」は、読者アンケート（[../data/arc_reception.md](../data/arc_reception.md)）の理由欄から出した型で、アンケートの質問の偏り・アニメ化の交絡が大きい。',
        '- [感情の起伏の型](macro_emotional-arc-shapes.md) は本調査の再現でも上位3モードのみ再現し、「6つの型」は確認できなかった。',
        '- 反例・条件は各ファイルの「効きにくい条件・反例」に書いた。点検表は [../checklist.md](../checklist.md)。']
(d / 'index.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(n, 'techniques')
