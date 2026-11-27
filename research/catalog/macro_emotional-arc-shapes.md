---
名前：感情の起伏の型（巻全体のアーク）
階層：マクロ（巻・シリーズ全体）
定義：巻全体の感情の起伏（語の平均的な幸福度の推移）を、上昇・下降・谷・山・複合の基本形として捉え、巻ごと・シリーズ全体の起伏を設計・点検する。
効く仕組み：仮説: 読者の感情は物語の幸運・不運の上下に沿って動き、型は人気のある物語の共通の骨格を捉える。ただし、この測定は単語の感情価の近似で、読者の感情の直接測定ではない。
使われた事例：
- Reagan et al. 2016 の6つの基本形（Rags to riches、Tragedy、Man in a hole、Icarus、Cinderella、Oedipus）。
- 本調査の再現（../analysis/results.md）: Gutenberg の39作。上位3モードは再現（単調な上昇／谷のあとの回復／山谷山）、4番目以降は不規則。Wizard of Oz は基準曲線 Cinderella に相関0.78、Frankenstein は Oedipus に0.63。詳しく見た他の3作（Pride and Prejudice、Great Expectations、Dracula）は0.34〜0.56。
効果の証拠：
- [データ] Reagan et al. 2016（1,327作）: 6つの基本形を3手法（SVD、階層クラスタリング、SOM）で支持。ダウンロード数の中央値は Icarus と Oedipus・Cinderella 周辺で高い。ダウンロードは成功の粗い代理。
- [データ（再現）] 本調査の39作で上位3モードは頑健（窓幅5000〜2万語でも一致0.80〜0.92）、4番目以降はランダム半分割で不安定（平均一致0.5）。「ちょうど6」は確認できず。原著者の再現ノートも k=6 の分割の頑健性に懸念を示す。
- [データ（近縁）] Bizzoni et al. 2021: Andersen 童話で感情の起伏の一貫性と Goodreads 評価が弱〜中程度の相関（r≈.19〜.40、小標本）。
- [データ（否定的）] Boyd et al. 2020: 標準的な構造への適合度と人気の関連は得られなかった。
効きにくい条件・反例：
- 辞書法は文脈（否定・皮肉・多義）を扱えず、Swafford の批判（平滑化のリンギング、検証基準の欠如）に対する決着はついていない。
- 古典・英語・翻訳に偏り、現代の長編ファンタジーの代表ではない。
- 型と評価の対応はダウンロード数が代理で、因果ではない。
長編シリーズでの注意点：
- 巻ごとの起伏とシリーズ全体の起伏は別。シリーズ全体の起伏は本調査で未検証（現代作の本文を扱えないため）。自分の原稿には ../analysis/analyze_arc.py を使える。
- 1万語窓は場面より粗い。長編全体を1本で計算すると巻内の山谷が平滑化される。巻ごとに別ファイルで比べる。
関連する技法：value-turn, heros-journey-stages, beat-sheet-positions
出典：
- Reagan et al. 2016: https://epjdatascience.springeropen.com/articles/10.1140/epjds/s13688-016-0093-1
- Reagan 再現ノート: https://github.com/andyreagan/core-stories
- Swafford の批判: https://annieswafford.wordpress.com/2015/03/02/syuzhet
- Bizzoni et al. 2021: https://aclanthology.org/2021.nlp4dh-1.1.pdf
- Boyd et al. 2020: https://www.science.org/doi/10.1126/sciadv.aba2196
- Elkins 2022: https://www.cambridge.org/core/elements/abs/shapes-of-stories/3047F01956467FA981DB9F14A18A6725
- 本調査の再現: ../analysis/results.md
---
