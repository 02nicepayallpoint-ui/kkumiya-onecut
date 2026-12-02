"""app_scene PNG → WebP 변환 (학생 화면 로딩 최적화).

- 원본 PNG는 완성카드_original/ 에 그대로 보존
- app_scene_webp/ 에 800x800 WebP(품질 82) 생성
- 파일명은 동일 (.png → .webp)
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "app_scene"
OUT = ROOT / "app_scene_webp"
OUT.mkdir(exist_ok=True)

SIZE = 800
QUALITY = 82

files = sorted(SRC.glob("*.png"))
total_before = total_after = 0
for p in files:
    im = Image.open(p).convert("RGB")
    im.thumbnail((SIZE, SIZE), Image.LANCZOS)
    dst = OUT / (p.stem + ".webp")
    im.save(dst, "WEBP", quality=QUALITY, method=6)
    total_before += p.stat().st_size
    total_after += dst.stat().st_size

print(f"변환: {len(files)}장")
print(f"PNG 합계: {total_before/1024/1024:.1f}MB")
print(f"WebP 합계: {total_after/1024/1024:.1f}MB")
print(f"축소율: {(1-total_after/total_before)*100:.1f}%")
print(f"출력: {OUT}")
