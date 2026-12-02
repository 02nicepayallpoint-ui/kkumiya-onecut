"""Unit2 2-2 포스터 → 장면 WebP 일괄 추출."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import json

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "unit2_temp"
OUT = ROOT / "app_scene_webp"
QA = ROOT / "qa_sheets"
OUT.mkdir(exist_ok=True)
QA.mkdir(exist_ok=True)

DEFAULT = {"top": 0.27, "bottom": 0.12}

def longest_run(mask):
    best = None
    start = None
    for i, v in enumerate(mask):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if best is None or (i - start) > (best[1] - best[0]):
                best = (start, i)
            start = None
    if start is not None and (len(mask) - start) > (best[1] - best[0] if best else 0):
        best = (start, len(mask))
    return best

def detect(arr):
    h, w, _ = arr.shape
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    yellow = (r > 235) & (g > 170) & (g < 245) & (b < 140)
    red = (r > 180) & (g < 100) & (b < 100)
    pink = (r > 243) & (g > 210) & (b > 208) & ((r - b) < 55)
    top_limit = int(h * 0.45)
    band = longest_run((yellow[:top_limit].sum(axis=1) > w * 0.08))
    if band is None:
        band = longest_run((red[:top_limit].sum(axis=1) > w * 0.10))
    top = min(0.46, max(0.15, (band[1] + 10) / h)) if band else DEFAULT["top"]
    start = int(h * 0.76)
    pband = longest_run((pink[start:].sum(axis=1) > w * 0.15))
    bottom = min(0.32, max(0.05, (h - (start + pband[0] - 8) + 8) / h)) if pband else DEFAULT["bottom"]
    return round(top, 3), round(bottom, 3)

font = ImageFont.truetype(r"C:\Windows\Fonts\malgun.ttf", 16)
thumbs = []
for p in sorted(SRC.glob("*.png")):
    im = Image.open(p).convert("RGB")
    arr = np.asarray(im)
    top, bottom = detect(arr)
    h, w = arr.shape[:2]
    scene = im.crop((0, int(h * top), w, int(h - h * bottom)))
    scene.thumbnail((800, 800), Image.LANCZOS)
    sw, sh = scene.size
    size = max(sw, sh)
    band_space = (size - sh) / 2
    new_h = int(sh + band_space * 1.5)
    new_w = int(sw * new_h / sh)
    scene = scene.resize((new_w, new_h), Image.LANCZOS)
    canvas = Image.new("RGB", (size, size), (255, 255, 255))
    canvas.paste(scene, ((size - new_w) // 2, (size - new_h) // 2))
    dst = OUT / (p.stem + ".webp")
    canvas.save(dst, "WEBP", quality=82, method=6)
    print(f"{p.name}: top={top}, bottom={bottom} -> {dst.name}")
    t = canvas.copy(); t.thumbnail((300, 300)); thumbs.append((p.name, t))

sheet = Image.new("RGB", (5 * 310, 2 * 340), (235, 238, 243))
d = ImageDraw.Draw(sheet)
for i, (name, t) in enumerate(thumbs):
    x, y = (i % 5) * 310, (i // 5) * 340
    sheet.paste(t, (x + 5, y + 5))
    d.text((x + 5, y + 310), name, font=font, fill=(30, 35, 45))
sheet.save(QA / "unit2_sheet.png")
print("done", len(thumbs))
