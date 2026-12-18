"""Used by the deploy job: put each page's style.css inside the page itself, so a
browser can never combine a new page with an old saved stylesheet."""
import sys
from pathlib import Path

LINK = '<link rel="stylesheet" href="style.css">'

for site in sys.argv[1:]:
    for page in Path(site).rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        if LINK in html:
            css = (page.parent / "style.css").read_text(encoding="utf-8")
            page.write_text(html.replace(LINK, f"<style>\n{css}</style>"), encoding="utf-8", newline="\n")
            print(f"inlined {page}")
