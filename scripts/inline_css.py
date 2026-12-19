"""Used by the deploy job: put each page's local stylesheets inside the page itself, so a
browser can never combine a new page with an old saved stylesheet."""
import re
import sys
from pathlib import Path

LINK = re.compile(r'<link rel="stylesheet" href="((?!https?:)[^"]+\.css)">')

for site in sys.argv[1:]:
    for page in Path(site).rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        new = LINK.sub(lambda m: f"<style>\n{(page.parent / m[1]).read_text(encoding='utf-8')}</style>", html)
        if new != html:
            page.write_text(new, encoding="utf-8", newline="\n")
            print(f"inlined {page}")
