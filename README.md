# CONQRETE Grid website

The public site for CONQRETE Grid, meant for https://grid.conqrete.co.in.

- `public/` is what Vercel serves. No build step runs there.
- `src/site.html` is the page to edit. Run `python3 src/build.py` to write `public/index.html`.
- `src/shops.html` is the page for shops (/shops), built into `public/shops.html` by the same script. Its sign-up button goes to `/signup`, which vercel.json sends to the app.
- `src/mark.py` holds the logo.
- The "Request access" form sends nothing until `LEADS_ENDPOINT` in `src/site.html` is set.

Fonts: Geist (OFL). 3D scene: three.js r170 (MIT). Icons: Lucide (ISC).
