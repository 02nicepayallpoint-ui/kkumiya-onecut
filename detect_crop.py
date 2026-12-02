"""포스터 카드에서 노란 뜻 캡슐 / 핑크 하단 캡션 위치를 색상으로 감지해
이미지별 크롭 비율(crop_config.json)을 만든다."""
from pathlib import Path
from PIL import Image
import numpy as np
import json

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "완성카드_original"
OUT = ROOT / "crop_config.json"
DEFAULT = {"top": 0.27, "bottom": 0.12}

result = {}
for p in sorted(SRC.glob("*.png")):
    arr = np.asarray(Image.open(p).convert("RGB"))
    h, w, _ = arr.shape
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]

    yellow = (r > 235) & (g > 170) & (g < 245) & (b < 140)
    pink = (r > 243) & (g > 210) & (b > 208) & ((r - b) < 55)
    red = (r > 180) & (g < 100) & (b < 100)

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

    top_limit = int(h * 0.45)
    band = longest_run((yellow[:top_limit].sum(axis=1) > w * 0.08))
    if band is None:
        band = longest_run((red[:top_limit].sum(axis=1) > w * 0.10))
    edge = band[1] + 10 if band else int(h * DEFAULT["top"])

    start = int(h * 0.76)
    pband = longest_run((pink[start:].sum(axis=1) > w * 0.15))
    if pband:
        pink_top = start + pband[0] - 8
        bottom_edge = h - pink_top + 8
    else:
        bottom_edge = int(h * DEFAULT["bottom"])

    top = round(min(0.46, max(0.15, edge / h)), 3)
    bottom = round(min(0.32, max(0.05, bottom_edge / h)), 3)
    if abs(top - DEFAULT["top"]) > 0.015 or abs(bottom - DEFAULT["bottom"]) > 0.015:
        result[p.name] = {"top": top, "bottom": bottom}

OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"감지 완료: {len(result)}장 조정 필요 / {len(list(SRC.glob('*.png')))}장 전체")
for n, v in list(result.items())[:20]:
    print(f"  {n}: top={v['top']}, bottom={v['bottom']}")
