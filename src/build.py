"""Builds public/index.html from src/site.html and public/shops.html from src/shops.html.  Run: python3 src/build.py"""
import re, pathlib, sys
S = pathlib.Path(__file__).parent
sys.path.insert(0, str(S))
import mark
site = (S / "site.html").read_text()

# the styles both pages share: fonts and buttons, navigation and hero, questions, the last section with the footer
css = re.findall(r"<style>\n.*?</style>", site, re.S)
BASE = "\n".join([css[0], css[1]] + [c for c in css if ".faq{" in c or ".end{" in c])

def build(s, out):
    s = re.sub(r"\{\{([a-z0-9-]+)\}\}", r'<svg class="i" aria-hidden="true"><use href="#i-\1"/></svg>', s)
    s = re.sub(r'<meta name="claude:search"[^>]*>\n', "", s)
    for k, v in {"BASE": BASE, "SPRITE": (S / "icons.svg").read_text(), "META": (S / "meta.html").read_text(), "MARK": mark.mark(), "PB": mark.LANE, "PH": mark.BP, "HOT": ""}.items():
        s = s.replace(f"<!--{k}-->", v)
    (S.parent / "public" / out).write_text(s)

build(site, "index.html")
build((S / "shops.html").read_text(), "shops.html")
(S.parent / "public" / "favicon.svg").write_text(mark.icon())
