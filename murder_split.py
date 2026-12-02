"""murder/lift 10장: 장면 추출 + WebP 변환 + QA 시트."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np

DL = Path(r"C:\Users\user2\Downloads")
ROOT = Path(__file__).resolve().parent
SRC = ROOT / "murder_temp"
OUT = ROOT / "app_scene_webp"
QA = ROOT / "qa_sheets"
SRC.mkdir(exist_ok=True); OUT.mkdir(exist_ok=True); QA.mkdir(exist_ok=True)

# 다운로드 최신 10장 (1~10)
files = []
for i in range(1, 11):
    matches = list(DL.glob(f"*03_51_4{i}-*.png")) + list(DL.glob(f"*03_52_0{i}-*.png"))
    if not matches:
        matches = sorted(DL.glob("ChatGPT 이미지 2026년 11월 29일*.png"), key=lambda p: p.stat().st_mtime)
        matches = [matches[i-1]] if len(matches) >= i else []
    if matches:
        files.append(matches[0])

# 파일명 기준 정렬 (타임스탬프 -1..-10)
files = sorted(DL.glob("ChatGPT 이미지 2026년 11월 29일*.png"), key=lambda p: p.stat().st_mtime)
print("files:", len(files))

WORDS = [
 ("murder", "살인"), ("murderer", "살인자"), ("divide", "나누다"), ("division", "분할"),
 ("indivisible", "나눌수없는"), ("tidy", "깔끔한"), ("pale", "창백한"), ("wipe", "닦다"),
 ("lift", "들다"), ("lift", "태워주다"),
]

def longest_run(mask):
    best = None; start = None
    for i, v in enumerate(mask):
        if v and start is None: start = i
        elif not v and start is not None:
            if best is None or (i - start) > (best[1] - best[0]): best = (start, i)
            start = None
    if start is not None and (len(mask) - start) > (best[1] - best[0] if best else 0): best = (start, len(mask))
    return best

def detect(arr):
    h, w, _ = arr.shape
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    yellow = (r > 235) & (g > 170) & (g < 245) & (b < 140)
    red = (r > 180) & (g < 100) & (b < 100)
    pink = (r > 243) & (g > 210) & (b > 208) & ((r - b) < 55)
    tl = int(h * 0.45)
    band = longest_run((yellow[:tl].sum(axis=1) > w * 0.08)) or longest_run((red[:tl].sum(axis=1) > w * 0.10))
    top = min(0.46, max(0.15, (band[1] + 10) / h)) if band else 0.27
    st = int(h * 0.76)
    pb = longest_run((pink[st:].sum(axis=1) > w * 0.15))
    bottom = min(0.32, max(0.05, (h - (st + pb[0] - 8) + 8) / h)) if pb else 0.12
    return round(top, 3), round(bottom, 3)

font = ImageFont.truetype(r"C:\Windows\Fonts\malgun.ttf", 16)
thumbs = []
for i, (src, (word, meaning)) in enumerate(zip(files, WORDS), 1):
    im = Image.open(src).convert("RGB")
    arr = np.asarray(im)
    top, bottom = detect(arr)
    h, w = arr.shape[:2]
    scene = im.crop((0, int(h*top), w, int(h - h*bottom)))
    scene.thumbnail((800, 800), Image.LANCZOS)
    sw, sh = scene.size; size = max(sw, sh)
    band = (size - sh) / 2
    nh = int(sh + band * 1.5); nw = int(sw * nh / sh)
    scene = scene.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGB", (size, size), (255, 255, 255))
    canvas.paste(scene, ((size - nw)//2, (size - nh)//2))
    name = f"{word}_{meaning}.webp"
    canvas.save(OUT / name, "WEBP", quality=82, method=6)
    print(i, name, f"top={top} bottom={bottom}")
    t = canvas.copy(); t.thumbnail((300, 300)); thumbs.append((name, t))

sheet = Image.new("RGB", (5*310, 2*340), (235,238,243)); d = ImageDraw.Draw(sheet)
for i, (name, t) in enumerate(thumbs):
    x, y = (i%5)*310, (i//5)*340
    sheet.paste(t, (x+5, y+5)); d.text((x+5, y+310), name, font=font, fill=(30,35,45))
sheet.save(QA / "murder_sheet.png")
print("done", len(thumbs))
