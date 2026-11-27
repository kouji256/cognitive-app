from pathlib import Path
OUT = Path('/home/user/cognitive-app/research/catalog')
LV = {'micro': 'ミクロ（場面）', 'meso': 'メソ（章・編）', 'macro': 'マクロ（巻・シリーズ全体）'}
def W(level, slug, name, definition, mech, cases, evidence, counter, series, related, sources):
    def blk(x):
        return x if isinstance(x, str) else "\n" + "\n".join("- " + i for i in x)
    txt = "---\n名前：{}\n階層：{}\n定義：{}\n効く仕組み：{}\n使われた事例：{}\n効果の証拠：{}\n効きにくい条件・反例：{}\n長編シリーズでの注意点：{}\n関連する技法：{}\n出典：{}\n---\n".format(
        name, LV[level], definition, blk(mech), blk(cases), blk(evidence), blk(counter), blk(series), related, blk(sources))
    (OUT / f"{level}_{slug}.md").write_text(txt, encoding='utf-8')
