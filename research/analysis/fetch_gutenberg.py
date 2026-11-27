#!/usr/bin/env python3
"""Project Gutenberg の長編を GITenberg 経由(raw.githubusercontent.com)で取得する。

www.gutenberg.org は本セッションの環境から到達できなかったため、Gutenberg の本文を
Git 化した GITenberg 組織(https://github.com/GITenberg)の raw ファイルを使う。
GITenberg のリポジトリ名は「題名_ID」。名前を推測し、404 なら gh の検索で解決する。

出力: corpus/<id>.txt (git 管理外)、corpus_manifest.csv (id, title, author, repo, bytes, source_url)
本文は複製・再配布しない(.gitignore で除外)。
"""
import csv
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "corpus"

# (Gutenberg ID, 題名, 著者, 区分)  区分: deep=詳しく見る5作 / fantasy / classic
BOOKS = [
    (84, "Frankenstein", "Shelley", "deep"),
    (1342, "Pride and Prejudice", "Austen", "deep"),
    (1400, "Great Expectations", "Dickens", "deep"),
    (345, "Dracula", "Stoker", "deep"),
    (55, "The Wonderful Wizard of Oz", "Baum", "deep"),
    (11, "Alice's Adventures in Wonderland", "Carroll", "fantasy"),
    (16, "Peter Pan", "Barrie", "fantasy"),
    (325, "Phantastes", "MacDonald", "fantasy"),
    (236, "The Jungle Book", "Kipling", "fantasy"),
    (35, "The Time Machine", "Wells", "sf"),
    (36, "The War of the Worlds", "Wells", "sf"),
    (164, "Twenty Thousand Leagues under the Sea", "Verne", "sf"),
    (103, "Around the World in Eighty Days", "Verne", "adv"),
    (2166, "King Solomon's Mines", "Haggard", "adv"),
    (3155, "She", "Haggard", "adv"),
    (139, "The Lost World", "Doyle", "adv"),
    (120, "Treasure Island", "Stevenson", "adv"),
    (421, "Kidnapped", "Stevenson", "adv"),
    (43, "Strange Case of Dr Jekyll and Mr Hyde", "Stevenson", "classic"),
    (2701, "Moby Dick", "Melville", "classic"),
    (98, "A Tale of Two Cities", "Dickens", "classic"),
    (730, "Oliver Twist", "Dickens", "classic"),
    (766, "David Copperfield", "Dickens", "classic"),
    (1260, "Jane Eyre", "Bronte", "classic"),
    (768, "Wuthering Heights", "Bronte", "classic"),
    (158, "Emma", "Austen", "classic"),
    (161, "Sense and Sensibility", "Austen", "classic"),
    (105, "Persuasion", "Austen", "classic"),
    (141, "Mansfield Park", "Austen", "classic"),
    (121, "Northanger Abbey", "Austen", "classic"),
    (174, "The Picture of Dorian Gray", "Wilde", "classic"),
    (219, "Heart of Darkness", "Conrad", "classic"),
    (1661, "The Adventures of Sherlock Holmes", "Doyle", "classic"),
    (2852, "The Hound of the Baskervilles", "Doyle", "classic"),
    (514, "Little Women", "Alcott", "classic"),
    (76, "Adventures of Huckleberry Finn", "Twain", "classic"),
    (74, "The Adventures of Tom Sawyer", "Twain", "classic"),
    (599, "Vanity Fair", "Thackeray", "classic"),
    (110, "Tess of the d'Urbervilles", "Hardy", "classic"),
    (145, "Middlemarch", "Eliot", "classic"),
    (135, "Les Miserables", "Hugo", "classic"),
    (1184, "The Count of Monte Cristo", "Dumas", "classic"),
    (1257, "The Three Musketeers", "Dumas", "classic"),
    (2600, "War and Peace", "Tolstoy", "classic"),
    (521, "Robinson Crusoe", "Defoe", "classic"),
    (829, "Gulliver's Travels", "Swift", "classic"),
    (215, "The Call of the Wild", "London", "classic"),
    (910, "White Fang", "London", "classic"),
    (940, "The Last of the Mohicans", "Cooper", "classic"),
    (2554, "Crime and Punishment", "Dostoyevsky", "classic"),
    (209, "The Turn of the Screw", "James", "classic"),
    (244, "A Study in Scarlet", "Doyle", "classic"),
    (2641, "A Room with a View", "Forster", "classic"),
]

NAME_FIXES = {}  # 手動で解決した ID -> リポジトリ名(必要になれば追記)


def get(url: str, timeout: int = 60) -> bytes | None:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError:
        return None
    except Exception as e:  # noqa: BLE001
        print("  net error:", e, file=sys.stderr)
        return None


def guess_repos(gid: int, title: str) -> list[str]:
    slug = "".join(c if c.isalnum() or c in " -" else "" for c in title).strip().replace(" ", "-")
    cands = [f"{slug}_{gid}"]
    if slug.startswith("The-"):
        cands.append(f"{slug[4:]}_{gid}")
    return cands


def search_repo(gid: int, title: str) -> str | None:
    words = " ".join(w for w in title.replace("'", "").split() if len(w) > 3)[:60]
    time.sleep(7)  # 検索 API のレート制限対策
    r = subprocess.run(
        ["gh", "api", "-X", "GET", "search/repositories", "-f", f"q=org:GITenberg {words} in:name"],
        capture_output=True, text=True,
    )
    try:
        items = json.loads(r.stdout).get("items", [])
    except Exception:  # noqa: BLE001
        return None
    for it in items:
        if it["name"].endswith(f"_{gid}"):
            return it["name"]
    return None


def fetch_one(gid: int, title: str):
    repos = [NAME_FIXES[gid]] if gid in NAME_FIXES else guess_repos(gid, title)
    for attempt in range(2):
        for repo in repos:
            for fn in (f"{gid}.txt", f"{gid}-0.txt", f"pg{gid}.txt"):
                for branch in ("master", "main"):
                    url = f"https://raw.githubusercontent.com/GITenberg/{repo}/{branch}/{fn}"
                    data = get(url)
                    if data and len(data) > 20000:
                        return repo, url, data
        if attempt == 0:
            found = search_repo(gid, title)
            if not found:
                break
            repos = [found]
    return None


def main() -> None:
    CORPUS.mkdir(exist_ok=True)
    manifest = HERE / "corpus_manifest.csv"
    rows = []
    for gid, title, author, kind in BOOKS:
        dst = CORPUS / f"{gid}.txt"
        if dst.exists() and dst.stat().st_size > 20000:
            print(f"cached {gid} {title}")
            rows.append([gid, title, author, kind, "cached", dst.stat().st_size, ""])
            continue
        res = fetch_one(gid, title)
        if res is None:
            print(f"FAILED {gid} {title}")
            rows.append([gid, title, author, kind, "FAILED", 0, ""])
            continue
        repo, url, data = res
        dst.write_bytes(data)
        print(f"ok {gid} {title} ({len(data)//1024} KB) {repo}")
        rows.append([gid, title, author, kind, repo, len(data), url])
    with open(manifest, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["gutenberg_id", "title", "author", "kind", "repo", "bytes", "source_url"])
        w.writerows(rows)
    ok = sum(1 for r in rows if r[4] != "FAILED")
    print(f"{ok}/{len(rows)} 件取得")


if __name__ == "__main__":
    main()
