"""Builds public/index.html from src/site.html.  Run: python3 src/build.py"""
import re, pathlib, sys
S = pathlib.Path(__file__).parent
sys.path.insert(0, str(S))
import mark
s = (S / "site.html").read_text()
s = re.sub(r"\{\{([a-z0-9-]+)\}\}", r'<svg class="i" aria-hidden="true"><use href="#i-\1"/></svg>', s)
s = re.sub(r'<meta name="claude:search"[^>]*>\n', "", s)
for k, v in {"SPRITE": (S / "icons.svg").read_text(), "META": (S / "meta.html").read_text(), "MARK": mark.mark(), "PB": mark.LANE, "PH": mark.BP, "HOT": ""}.items():
    s = s.replace(f"<!--{k}-->", v)
(S.parent / "public" / "index.html").write_text(s)
(S.parent / "public" / "favicon.svg").write_text(mark.icon())
