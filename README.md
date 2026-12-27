# CONQRETE Grid website

The public site for CONQRETE Grid, meant for https://grid.conqrete.in.

- `public/` is what Vercel serves. No build step runs there.
- `src/site.html` is the page to edit. Run `python3 src/build.py` to write `public/index.html`.
- `src/mark.py` holds the logo.
- The "Request access" form sends nothing until `LEADS_ENDPOINT` in `src/site.html` is set.

Fonts: Geist (OFL). 3D scene: three.js r170 (MIT). Icons: Lucide (ISC).
