"""Install interactive diagrams in the website: python share.py /tmp/<name>.html ...

Each goes to ../site/d/<name>.html. Every page made by Archify carries the same fonts, styles and code, over 1 MB of it. This moves
that part into ../site/archify/, so that a browser loads it once, and adds inline.js, which fits a diagram into a page of the site.
"""

import json
import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
PAGES = SITE / "d"
HEAD = "archify/head.js"  # writes the styles and texts while the page loads, so the page ends up as Archify made it
VIEWER = "archify/viewer.js"
SHARED = [
    (r'<style id="archify-fonts">.*?</style>', f'<script src="../{HEAD}"></script>'),
    (r"<style>.*?</style>", '<script src="../archify/inline.js"></script>'),
    (r'<script type="application/json" id="archify-software-notices">.*?</script>', ""),
    (r'<script id="archify-i18n-data".*?</script>', ""),
]
CREDIT = "/* From Archify 3.4.0, https://github.com/tt-a1i/archify, Apache License 2.0. Made by docs/architecture/share.py. */\n"


def take(page: str, pattern: str, instead: str) -> tuple[str, str]:
    found = re.search(pattern, page, re.S)
    if not found:
        raise SystemExit(f"not a page from the expected Archify version: no {pattern}")
    return found[0], page[: found.start()] + instead + page[found.end() :]


def split(page: str) -> tuple[str, dict[str, str]]:
    parts = []
    for pattern, instead in SHARED:
        part, page = take(page, pattern, instead)
        parts.append(part)
    code, page = take(page, r"<script>\n    var Archify = .*?</script>", f'<script src="../{VIEWER}"></script>')
    text = json.dumps("\n".join(parts), ensure_ascii=False)
    page = page.replace('href="how.html#', 'href="../how.html#')  # Archify only takes links within one folder
    return page, {
        HEAD: f"{CREDIT}document.write({text});\n",
        VIEWER: CREDIT + code.removeprefix("<script>").removesuffix("</script>"),
    }


def main(paths: list[str]) -> None:
    pages = {Path(p).name: split(Path(p).read_text(encoding="utf-8")) for p in paths}
    shared = next(iter(pages.values()))[1]
    if any(s != shared for _, s in pages.values()):
        raise SystemExit("these pages come from different versions of Archify")
    changed = any(not (SITE / f).exists() or (SITE / f).read_text(encoding="utf-8") != s for f, s in shared.items())
    others = {f.name for f in PAGES.glob("*.html") if HEAD in f.read_text(encoding="utf-8")} - set(pages)
    if changed and others:
        raise SystemExit(f"the shared part has changed: make these again too: {', '.join(sorted(others))}")
    for folder in (SITE / "archify", PAGES):
        folder.mkdir(parents=True, exist_ok=True)
    for path, text in [*((SITE / f, s) for f, s in shared.items()), *((PAGES / n, p) for n, (p, _) in pages.items())]:
        path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
