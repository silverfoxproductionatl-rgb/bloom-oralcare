# BLOOM ORAL CARE Tokyo  Website renewal (proposal)

Renewal proposal for [bloom-oralcare-tokyo.jp](https://bloom-oralcare-tokyo.jp/) (BLOOM ORAL CARE Tokyo, 港区港南 / 品川駅港南口).
Website designed by **Silver Fox Production ATL, Inc.**

## Design direction (Web Design Consultation codes)

D04 Minimal/Clean · B03 Expert · S02 Slightly rounded cards · C01 Full-bleed photo cards · K04 Raised ·
G02 Standard spacing · H01 Full-screen photo hero · L05 Editorial · P01 Full bleed · M04 Brand colour menu ·
BG1 White · CP5 Muted · T02 Mincho (Shippori Mincho + Cormorant Garamond) · A03 Lively motion

Brand green `#017440` is taken from the clinic logo, gold `#9f8540` from the current site.
The watercolour flowers of the current site are used as the art on the price cards.

## Structure

```
index.html doctor.html tour.html price.html about.html recruit.html contact.html news.html privacy.html 404.html
assets/css/site.css   shared styles
assets/js/site.js     shared card viewer, menu, hero slideshow, reveal
assets/img/           photos, logo, illustrations from the current site (WebP, -sm = card size)
assets/video/         clinic tour videos from the current site
build.py              generator for every HTML page (text and prices live here)
tools/assets.json     list of the current site's assets
tools/fetch_assets.py downloads them into assets/ (run by .github/workflows/assets.yml)
tools/privacy.html    privacy policy text
```

Page names match the current site (`/doctor`, `/tour`, `/price`, `/about`, `/recruit`, `/contact`, `/news`, `/privacy`);
GitHub Pages serves `doctor.html` at `/doctor`, so existing links keep working.

## Editing

Edit text in `build.py`, then run `python3 build.py`. The build adds a content hash to the CSS and JS
URLs (`site.css?v=xxxx`), so browsers load the latest files after every deploy (cache busting).

### Card viewer (shared on every page)

Any element with `data-card` inside a `data-deck` container is an expandable card: click or tap to open,
swipe or mouse drag left/right (also arrow buttons, ←/→ keys and trackpad gestures) to move within the deck,
swipe down, click outside, Esc or × to close. The × sits on the top right of the card photo.
The scroll position is kept on close. Each deck sets its open size with `data-vw`, `data-vh` and photo ratio with `data-mar`.
Cards also open from a URL hash, e.g. `price.html#price-implant`.

## Publishing

GitHub Pages from `main` (root). Every push to `main` redeploys.

## Before going live on bloom-oralcare-tokyo.jp

1. Set `PREVIEW = False` in `build.py` and run `python3 build.py` (removes `noindex`, adds canonical, opens robots.txt).
2. Connect the contact form to a real form service (it is disabled in the preview).
3. Point the domain to the new hosting and add a `CNAME` file.
