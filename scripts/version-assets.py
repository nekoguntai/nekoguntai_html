"""Version local asset URLs in HTML without reformatting the page."""
import hashlib
import re
import sys
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(sys.argv[1]).resolve()
EXTENSIONS = {".css", ".js", ".jsx", ".svg", ".png", ".webp", ".jpg", ".jpeg", ".ico"}
ATTRIBUTE = re.compile(r"""(\s(?:href|src)\s*=\s*)(["'])(.*?)\2""", re.I | re.S)


@lru_cache(maxsize=None)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:8]


class AssetLinks(HTMLParser):
    def __init__(self, page, source):
        super().__init__()
        self.page = page
        self.lines = [0, *(m.end() for m in re.finditer("\n", source))]
        self.edits = []

    def version(self, match):
        url = urlsplit(match[3])
        path = Path(unquote(url.path))
        if url.scheme or url.netloc or path.suffix.lower() not in EXTENSIONS:
            return match[0]
        asset = (ROOT / url.path.lstrip("/") if path.is_absolute() else self.page.parent / path).resolve()
        if not asset.is_relative_to(ROOT) or not asset.is_file():
            raise ValueError(f"{self.page}: missing local asset {url.path}")
        params = [p for p in url.query.split("&amp;") if p and p.split("=")[0] != "v"]
        params.append("v=" + digest(asset))
        versioned = url._replace(query="&amp;".join(params)).geturl()
        return f"{match[1]}{match[2]}{versioned}{match[2]}"

    def handle_starttag(self, tag, attrs):
        original = self.get_starttag_text()
        updated = ATTRIBUTE.sub(self.version, original)
        if updated != original:
            line, column = self.getpos()
            start = self.lines[line - 1] + column
            self.edits.append((start, start + len(original), updated))


for page in ROOT.rglob("*.html"):
    if any(part.startswith(".") for part in page.relative_to(ROOT).parts):
        continue
    source = page.read_text()
    parser = AssetLinks(page, source)
    parser.feed(source)
    parser.close()
    if parser.edits:
        for start, end, updated in reversed(parser.edits):
            source = source[:start] + updated + source[end:]
        page.write_text(source)
