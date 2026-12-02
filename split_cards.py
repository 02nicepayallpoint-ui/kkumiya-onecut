"""완성 포스터 카드 → 앱용 장면 이미지 분리.

사용법: python split_cards.py
- 완성카드_original/ 의 57장을 읽어 app_scene/ 에 장면만 저장
- 기본값: 상단 27%, 하단 12% 제거
- 예외는 crop_config.json 에 파일명으로 지정 (top/bottom 비율)
- QA용 contact_sheet_*.png 생성
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "완성카드_original"
OUT = ROOT / "app_scene"
QA = ROOT / "qa_sheets"
CONFIG_PATH = ROOT / "crop_config.json"
QA.mkdir(exist_ok=True)

DEFAULT = {"top": 0.27, "bottom": 0.12}
config = json.loads(CONFIG_PATH.read_text(encoding="utf-8")) if CONFIG_PATH.exists() else {}

font_path = r"C:\Windows\Fonts\malgun.ttf"
try:
    font = ImageFont.truetype(font_path, 20)
    font_small = ImageFont.truetype(font_path, 15)
except Exception:
    font = font_small = ImageFont.load_default()

files = sorted(p for p in SRC.glob("*.png"))
thumbs = []

for p in files:
    cfg = {**DEFAULT, **config.get(p.name, {})}
    im = Image.open(p).convert("RGB")
    w, h = im.size
    top = int(h * cfg["top"])
    bottom = int(h * cfg["bottom"])
    scene = im.crop((0, top, w, h - bottom))
    sw, sh = scene.size
    size = max(sw, sh)
    # 정사각형 캔버스의 위아래 흰 띠를 절반으로 줄임 (가로는 살짝 잘려나감)
    band = max(0, (size - sh) / 2)
    new_h = int(sh + band * 1.5)    # 원래 여백의 1/4만 남김 (한 번 더 50% 축소)
    scale = new_h / sh
    new_w = int(sw * scale)
    scene = scene.resize((new_w, new_h), Image.LANCZOS)
    canvas = Image.new("RGB", (size, size), (255, 255, 255))
    canvas.paste(scene, ((size - new_w) // 2, (size - new_h) // 2))
    canvas.save(OUT / p.name)
    thumbs.append((p.name, canvas.copy(), cfg))

print(f"분리 완료: {len(thumbs)}장 → {OUT}")

# QA 시트 (한 장에 12개, 4열 x 3행)
per_sheet = 12
cols, rows = 4, 3
cell_w, cell_h = 320, 360
for si in range(0, len(thumbs), per_sheet):
    batch = thumbs[si:si + per_sheet]
    sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), (235, 238, 243))
    d = ImageDraw.Draw(sheet)
    for idx, (name, img, cfg) in enumerate(batch):
        x = (idx % cols) * cell_w
        y = (idx // cols) * cell_h
        thumb = img.copy()
        thumb.thumbnail((300, 310))
        sheet.paste(thumb, (x + (cell_w - thumb.width) // 2, y + 5))
        label = f"{name}\n{int(cfg['top']*100)}% / {int(cfg['bottom']*100)}%"
        d.multiline_text((x + 8, y + 318), label, font=font_small, fill=(30, 35, 45), spacing=2)
    path = QA / f"contact_sheet_{si // per_sheet + 1}.png"
    sheet.save(path)
    print("QA 시트:", path.name)
