"""Download public web pages / PDFs listed in a text file and save them as plain-text documents.

    pip install -e ".[fetch]"
    python scripts/fetch_corpus.py data/sources.txt data/corpus_public

Each line of the sources file: <doc_id> <url>   (lines starting with # are ignored).
Use only documents you are allowed to use, and keep the source URL list in the repo.
After fetching, write questions for the new documents and point `corpus_dir` at the new folder."""

import io
import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader


def to_text(resp: requests.Response) -> str:
    ctype = resp.headers.get("content-type", "")
    if "pdf" in ctype or resp.url.lower().endswith(".pdf"):
        reader = PdfReader(io.BytesIO(resp.content))
        return "\n\n".join(page.extract_text() or "" for page in reader.pages)
    soup = BeautifulSoup(resp.text, "html.parser")
    for tag in soup(["script", "style", "nav", "header", "footer", "form"]):
        tag.decompose()
    lines = []
    for el in soup.find_all(["h1", "h2", "h3", "p", "li", "td"]):
        text = " ".join(el.get_text(" ").split())
        if not text:
            continue
        if el.name == "h1":
            text = f"# {text}"
        elif el.name in ("h2", "h3"):
            text = f"## {text}"
        lines.append(text)
    return "\n\n".join(lines)


def main(sources: str, out_dir: str):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for line in Path(sources).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        doc_id, url = line.split(maxsplit=1)
        if not re.fullmatch(r"[a-z0-9_\-]+", doc_id):
            print(f"skip {doc_id}: use lowercase letters, digits, - and _ only")
            continue
        resp = requests.get(url, timeout=30, headers={"User-Agent": "finrag-eval/0.1"})
        resp.raise_for_status()
        text = to_text(resp)
        if not text.lstrip().startswith("# "):
            text = f"# {doc_id.replace('_', ' ').title()}\n\n{text}"
        (out / f"{doc_id}.md").write_text(f"{text}\n\nSource: {url}\n", encoding="utf-8")
        print(f"saved {doc_id}: {len(text):,} chars")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
