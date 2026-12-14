# Metric Architecture Studio website

Static multi-page website (English, Albanian, German) for Metric Architecture Studio, Prishtina, Kosovo.

## What is here

| Path | What it is |
|---|---|
| `dist/` | **The finished website.** Upload this folder as-is to any static host. |
| `content.py` | All page text in English (`en`), Albanian (`sq`) and German (`de`). Edit text here. |
| `build.py` | Generator that turns `content.py` into the pages in `dist/`. |
| `site.css`, `site.js` | Styles and small scripts (copied into `dist/assets/`). |
| `IMAGE-BRIEF.md` | Which photos the site needs and how to name them. |
| `images/` | Photos used by the site. `hero.jpg` (home, portrait 4:5) and `studio.jpg` (Services + Studio pages, 16:9) are currently **placeholder 3D concept renders** made for this site; replace them with real project photos of the same name and rebuild. Project photos go here too, named `<category>-<n>.jpg`. |
| `tools/placeholder-render/` | The three.js scene used to generate the two placeholder renders (no third-party images, nothing to license). |

## Rebuild the site

Needs Python 3, no extra packages.

```bash
python3 build.py
```

This rewrites everything in `dist/`. Commit the updated `dist/` afterwards.

## Before the live launch

`build.py` has `PREVIEW = True` near the top. That is for the private review copy: it shows a yellow
preview bar, highlights placeholder text, and uses `index.html` in links so pages open from a file.

For the live site:

1. Replace the yellow-highlighted placeholders in `content.py` (phone, email, address, project details).
2. Add real photos to `images/` (see `IMAGE-BRIEF.md`).
3. Set `PREVIEW = False` in `build.py`.
4. Set the real domain in `SITE["domain"]` in `content.py` (used by `sitemap.xml`, `robots.txt`, canonical and hreflang tags).
5. Run `python3 build.py` and deploy `dist/`.

## Hosting

Any static host works: point it at the `dist/` folder, with no build command
(or `python3 build.py` as the build command if the host runs Python).
Examples: Netlify, Cloudflare Pages, Vercel, or GitHub Pages.
