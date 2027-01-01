#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pypdf>=5"]
# ///
"""Download the public documentation of competing POS systems as searchable text.

Usage: uv run --script fetch_sources.py [system ...]   (no argument: every system)

Writes doc/competitors/sources/<system>/: a .txt for every page and PDF, the PDF itself,
API specifications as they are, and INDEX.md. A page that fails keeps its earlier copy.
"""
import re
import sys
import time
import unicodedata
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from html.parser import HTMLParser
from io import BytesIO
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit

from pypdf import PdfReader

OUT = Path(__file__).resolve().parents[3] / "doc/competitors/sources"

# "pages" are fetched as listed; "sitemap" (or "index", a page with links) adds its addresses matching "match".
SYSTEMS = {
    "teron": {
        "pages": [
            "https://doc.teron.rs/maloprodaja.html",
            "https://doc.teron.rs/horeca.html",
            "https://api.teron.rs/",
            "https://www.teron.rs/teron-esir/",
            "https://www.teron.rs/teron-lpfr/",
            "https://www.teron.rs/teron-portal/",
            "https://www.teron.rs/teron-cloud-pos/",
            "https://www.teron.rs/teron-middleware/",
            "https://www.teron.rs/teron-horeca-pos/",
            "https://www.teron.rs/e-faktura/",
            "https://www.teron.rs/e-otpremnica/",
            "https://www.teron.rs/api-dokumentacija-za-integraciju-sa-teron-sistemom/",
            "https://www.teron.rs/pos-sistem-za-maloprodaju/",
        ],
    },
    "bokapos": {
        "pages": [
            "https://bokapos.rs/docs/BokaPOS-Korisnicko-uputstvo.pdf",
            "https://bokapos.rs/docs/BokaPOS-Opis-proizvoda.pdf",
            "https://bokapos.rs/docs/BokaPOS-Uputstvo-za-instalaciju.pdf",
            "https://bokapos.rs/docs/BokaPOS-Uputstvo-za-konfiguraciju.pdf",
            "https://bokapos.rs/docs/BokaPOS-API-uputstvo-za-integraciju.pdf",
            "https://api.bokapos.rs/openapi.yaml",
        ],
        "sitemap": "https://bokapos.rs/sitemap.xml",
        "match": r"bokapos\.rs/(dokumentacija|pitanja|cena|woocommerce|integracije|api|vodic)(/|$)",
    },
    "interpos": {
        "pages": [
            "https://interpos.rs/",
            "https://interpos.rs/uputstvo/",
            "https://interpos.rs/api/",
            "https://interpos.rs/dokumentacija/InterPos-tehnicka-dokumentacija.pdf",
        ],
    },
    "galeb": {
        "pages": [
            "https://aktivacija.efiskalizovan.rs/files/Galeb_LPFR_uputstvo.pdf",
            "https://aktivacija.efiskalizovan.rs/files/G_Winapp_korisnicko_uputstvo.pdf",
            "https://www.galeb-electronics.com/galeb-softveri/galeb-windows-esir",
            "https://www.galeb-electronics.com/galeb-softveri/galeb-lpfr",
        ],
        "sitemap": "https://www.galeb-electronics.com/sitemap.xml",
        "match": r"/(galeb-softveri|pitanja-korisnika|tehnicka-podrska|aktivacija-licence)(/|$)",
    },
    "epos": {
        "pages": [
            "https://www.epos.rs/wp-content/uploads/2024/12/ePos-korisnicko-uputstvo.pdf",
            "https://www.epos.rs/wp-content/uploads/2023/08/Uputstvo-za-koriscenje-kase-HCC-Z100-v2.3.pdf",
            "https://www.epos.rs/software-epos-fiskalne-kase/",
            "https://www.epos.rs/docs/",
            "https://www.epos.rs/korisnicka-pitanja/",
            "https://www.epos.rs/najcesca-pitanja-fiskalizacija/",
            "https://www.epos.rs/cenovnik/",
        ],
        "index": "https://www.epos.rs/docs-category/epos-fiskalna-aplikacija/",
        "match": r"epos\.rs/docs/(?!feed|page)[^/]+/$",
    },
    "tezga": {
        "pages": [
            "https://tezgafiskal.com/api/openapi.json",
            "https://tezgafiskal.com/api-dokumentacija.pdf",
            "https://tezgafiskal.com/instrukcije-povezivanje.pdf",
            "https://tezgafiskal.com/tezga-ekasa-prezentacija.pdf",
        ],
        "sitemap": "https://tezgafiskal.com/sitemap.xml",
        "match": r"tezgafiskal\.com/(cesta-pitanja-o-fiskalnoj-kasi|api-za-fiskalizaciju|sve-funkcije-fiskalne-kase"
                 r"|teme|vrste-kase|integracije|l-pfr|v-pfr|uporedi-pakete-fiskalne-kase|hardver-za-fiskalnu-kasu"
                 r"|sigurnost-i-zastita-podataka|tezga-na-telefonu|prelazak-na-tezgu|proizvod|enterprise)(/|$)",
    },
    "halkom": {
        "pages": [
            "https://halkom.rs/uputstva-i-preuzimanja/",
            "https://halkom.rs/halkom-esir/",
            "https://halkom.rs/halkom-esir-ugostiteljstvo/",
            "https://halkom.rs/softver/",
            "https://halkom.rs/podrska/",
            "https://halkom.rs/prelazak-sa-druge-kase/",
            "https://halkom.rs/probajte-program/",
            "https://halkom.rs/kalkulator-cene/",
            "https://halkom.rs/teron/",
            "https://halkom.rs/saveti/",
            "https://halkom.rs/saveti/kasa-nema-internet/",
            "https://halkom.rs/saveti/refundacija-fiskalnog-racuna/",
            "https://halkom.rs/saveti/provera-fiskalnog-racuna/",
        ],
    },
}

BLOCKS = {"p", "div", "li", "tr", "br", "section", "article", "table", "ul", "ol", "dt", "dd",
          "summary", "details", "pre", "blockquote", "figure", "button"}
SKIPPED = {"script", "style", "noscript", "svg", "nav", "footer", "template"}


class PageText(HTMLParser):
    """Text of a page with '#' headings and the address of every picture."""

    def __init__(self, url):
        super().__init__()
        self.url = url
        self.parts = []
        self.skipping = []

    def handle_starttag(self, tag, attrs):
        if tag in SKIPPED:
            self.skipping.append(tag)
        if self.skipping:
            return
        attrs = dict(attrs)
        if re.fullmatch(r"h[1-6]", tag):
            self.parts.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag in BLOCKS:
            self.parts.append("\n")
        elif tag in ("td", "th"):
            self.parts.append(" | ")
        elif tag == "img":
            src = attrs.get("data-src") or attrs.get("src") or ""
            if src and not src.startswith("data:"):
                self.parts.append(f"\n[image: {attrs.get('alt') or ''} {urljoin(self.url, src)}]\n")

    def handle_endtag(self, tag):
        if self.skipping:
            if tag == self.skipping[-1]:
                self.skipping.pop()
            return
        if re.fullmatch(r"h[1-6]", tag) or tag in BLOCKS:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skipping:
            self.parts.append(re.sub(r"\s+", " ", data))

    def text(self):
        text = re.sub(r"[ \t]+", " ", "".join(self.parts))
        return re.sub(r"\s*\n\s*\n\s*", "\n\n", re.sub(r" ?\n ?", "\n", text)).strip()


def download(url):
    request = urllib.request.Request(quote(url, safe=":/?&=%#"), headers={"User-Agent": "Mozilla/5.0 (docs reader)"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read(), response.headers


def pdf_text(data):
    reader = PdfReader(BytesIO(data))
    pages = [f"=== PAGE {n} ===\n{page.extract_text()}" for n, page in enumerate(reader.pages, 1)]
    info = reader.metadata
    # PDFs hold "fi" as one ligature character, which a search for "fiskal" would miss.
    return unicodedata.normalize("NFKC", "\n\n".join(pages)), str(info.get("/CreationDate", "") if info else "")


def file_name(url):
    parts = urlsplit(url)
    path = re.sub(r"\.html?$", "", unquote(parts.path).strip("/"))
    return re.sub(r"[^A-Za-z0-9._-]+", "-", path) or parts.netloc


def urls_of(system):
    urls = list(system["pages"])
    if "sitemap" in system:
        sitemap = download(system["sitemap"])[0].decode()
        found = re.findall(r"<loc>\s*(?:<!\[CDATA\[)?([^<\]\s]+)", sitemap)
        urls += [u for u in found if re.search(system["match"], u) and not re.search(r"/(en|ru)(/|$)", u)]
    if "index" in system:
        page = download(system["index"])[0].decode()
        urls += [u for u in re.findall(r'href="([^"#?]+)"', page) if re.search(system["match"], u)]
    return list(dict.fromkeys(urls))


def save(url, folder):
    data, headers = download(url)
    name = file_name(url)
    modified = headers.get("Last-Modified", "")
    if data.startswith(b"%PDF"):
        name = name.rsplit("/", 1)[-1].removesuffix(".pdf")
        (folder / f"{name}.pdf").write_bytes(data)
        text, created = pdf_text(data)
        modified = f"{modified} (PDF created {created})" if created else modified
    elif name.endswith((".json", ".yaml")):
        (folder / name).write_bytes(data)
        return name, len(data), modified
    else:
        page = PageText(url)
        page.feed(data.decode("utf-8", errors="replace"))
        text = page.text()
    fetched = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    (folder / f"{name}.txt").write_text(f"URL: {url}\nFetched: {fetched}\nLast-Modified: {modified}\n\n{text}\n")
    return f"{name}.txt", len(text), modified


def drop_repeated_lines(folder):
    """Menus and lists printed on most pages of a site make every page match every search."""
    pages = {f: f.read_text().split("\n") for f in folder.glob("*.txt") if not f.with_suffix(".pdf").exists()}
    if len(pages) < 10:
        return
    counts = Counter(line for lines in pages.values() for line in set(lines) if line.strip())
    for file, lines in pages.items():
        header, body = lines[:3], lines[3:]
        kept = header + [line for line in body if counts[line] <= len(pages) / 2]
        file.write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(kept)))


def main():
    names = sys.argv[1:] or list(SYSTEMS)
    if unknown := set(names) - set(SYSTEMS):
        sys.exit(f"Unknown system: {', '.join(sorted(unknown))}. Known: {', '.join(SYSTEMS)}")
    failed = 0
    for name in names:
        folder = OUT / name
        folder.mkdir(parents=True, exist_ok=True)
        rows = []
        for url in urls_of(SYSTEMS[name]):
            try:
                file, size, modified = save(url, folder)
                rows.append(f"| {file} | {size} | {modified} | {url} |")
            except Exception as error:
                failed += 1
                rows.append(f"| FAILED: {error} | | | {url} |")
                print(f"{name}: {url}: {error}", file=sys.stderr)
            time.sleep(0.4)
        drop_repeated_lines(folder)
        fetched = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
        header = f"# {name}\n\nFetched: {fetched}\n\n| File | Characters | Modified | URL |\n|---|---|---|---|\n"
        (folder / "INDEX.md").write_text(header + "\n".join(rows) + "\n")
        print(f"{name}: {len(rows)} sources")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
