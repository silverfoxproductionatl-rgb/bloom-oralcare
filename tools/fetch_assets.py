#!/usr/bin/env python3
"""Download the clinic's existing photos, logo, illustrations and videos into assets/.

Runs in GitHub Actions (.github/workflows/assets.yml) or locally:
    pip install pillow requests && python3 tools/fetch_assets.py
Existing files are skipped, so it is safe to run again.
"""
import io, json, pathlib, sys
import requests
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
cfg = json.loads((ROOT / "tools/assets.json").read_text())
base = cfg["base"]
img_dir, vid_dir, ico_dir = ROOT / "assets/img", ROOT / "assets/video", ROOT / "assets/icons"
for d in (img_dir, vid_dir, ico_dir):
    d.mkdir(parents=True, exist_ok=True)

def get(name):
    r = requests.get(base + name, timeout=120)
    r.raise_for_status()
    return r.content

changed = False
for key, spec in cfg["images"].items():
    out = img_dir / f"{key}.webp"
    if out.exists():
        continue
    raw = get(spec["src"])
    if spec.get("keep"):
        out.write_bytes(raw)
    else:
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        im.thumbnail((spec["max"], spec["max"]), Image.LANCZOS)
        im.save(out, "WEBP", quality=80, method=6)
        # smaller copy for cards
        sm = im.copy(); sm.thumbnail((1000, 1000), Image.LANCZOS)
        sm.save(img_dir / f"{key}-sm.webp", "WEBP", quality=78, method=6)
    print("saved", out.name); changed = True

# OGP image (1200x630 JPEG) from the lounge photo
og = img_dir / "og.jpg"
if not og.exists():
    im = Image.open(img_dir / "hero-lounge.webp").convert("RGB")
    w, h = im.size; th = int(w * 630 / 1200)
    im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th)).resize((1200, 630), Image.LANCZOS)
    im.save(og, "JPEG", quality=84); changed = True

# favicons from the logo mark area: a green square with the logo colour
fav = ico_dir / "favicon-32.png"
if not fav.exists():
    logo = Image.open(img_dir / "logo.webp").convert("RGBA")
    for size, name in ((32, "favicon-32.png"), (180, "apple-touch-icon.png"), (192, "icon-192.png")):
        canvas = Image.new("RGBA", (size, size), (255, 255, 255, 255))
        # crop the "B" of BLOOM from the wordmark
        h = logo.height; crop = logo.crop((0, 0, int(h * 0.9), h))
        crop.thumbnail((int(size * .78), int(size * .78)), Image.LANCZOS)
        canvas.paste(crop, ((size - crop.width) // 2, (size - crop.height) // 2), crop)
        canvas.save(ico_dir / name)
    Image.open(ico_dir / "favicon-32.png").save(ico_dir / "favicon.ico", sizes=[(32, 32)])
    changed = True

for key, src in cfg["videos"].items():
    out = vid_dir / f"{key}.mp4"
    if out.exists():
        continue
    out.write_bytes(get(src)); print("saved", out.name, out.stat().st_size); changed = True
    # poster frame is taken from a matching photo by build.py, no ffmpeg needed

print("changed" if changed else "nothing to do")
sys.exit(0)
