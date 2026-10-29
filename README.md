# Halloween Email Signature – Tejas Kor

Animated Halloween signature in Thinkitive brand colours. Bats wander around the signature margins
without covering any text; the name, title and contact details stay live, clickable HTML.

## Files

| File | Use |
| --- | --- |
| `gmail-signature-snippet.html` | Code for the Gmail signature editor (images served from this repo) |
| `gmail-signature.html` | Same signature as a full page, for opening in a browser and copy-pasting |
| `signature.html` | Local preview using the relative `assets/` folder |
| `assets/` | Animated GIF tiles, dot background and icons |
| `source/` | Animation source (`stage.html`) and build scripts |

Images load through jsDelivr: `https://cdn.jsdelivr.net/gh/Tejaskor/halloween-email-signature@main/assets/<file>`

## Add to Gmail

1. Open `gmail-signature.html` in Chrome, press Cmd+A, Cmd+C.
2. Gmail → Settings → See all settings → General → Signature → paste → Save Changes.

## Layout

The signature is a fixed 700×250 table. Four GIFs (left 240×250, top 460×30, right 50×190,
bottom 460×30) are slices of one 8-second animation, so the bats fly from tile to tile around
the 410×190 text cell.

## Rebuilding the animation

From `source/` (needs Chrome, `puppeteer-core`, `gifsicle`, Python with Pillow):

```sh
node check.mjs           # verify bat paths never enter the text block or the face
node render_stage.mjs    # render 64 frames at 1.5x
python slice.py ../assets
```
