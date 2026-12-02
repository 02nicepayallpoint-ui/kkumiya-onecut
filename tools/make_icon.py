from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

def make(size):
    im = Image.new("RGBA", (size, size), "#172338")
    d = ImageDraw.Draw(im)
    # 둥근 배경
    d.rounded_rectangle([0, 0, size-1, size-1], radius=int(size*0.22), fill="#172338")
    try:
        f = ImageFont.truetype(r"C:\Windows\Fonts\malgunbd.ttf", int(size*0.52))
        fs = ImageFont.truetype(r"C:\Windows\Fonts\malgun.ttf", int(size*0.12))
    except Exception:
        f = fs = ImageFont.load_default()
    d.text((size//2, size*0.38), "꿈", font=f, fill="#ffffff", anchor="mm")
    d.text((size//2, size*0.76), "kkumiya", font=fs, fill="#e75c54", anchor="mm")
    return im

for s in (192, 512):
    p = OUT / f"icon-{s}.png"
    make(s).save(p)
    print(p)
