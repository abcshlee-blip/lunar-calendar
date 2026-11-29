#!/usr/bin/env python3
"""음력 달력(Lunar Calendar) PWA 아이콘 생성.

index.html 의 원본 SVG 아이콘(보라 바탕 + 흰 달력 + '음')을 그대로 큰 해상도로
다시 그린 뒤 512/192/180 으로 줄여 저장한다. maskable 아이콘은 런처가 모서리를
잘라내므로 안전 영역(가운데 70%) 안에 그림을 줄여 다시 그린다.
"""
from PIL import Image, ImageDraw, ImageFont
import os

S = 1024          # 기준 해상도
SS = 2            # 슈퍼샘플 배수
W = S * SS

PURPLE = (0x3B, 0x2E, 0xB6)
PURPLE_LIGHT = (0x4F, 0x46, 0xE5)
WHITE = (255, 255, 255)

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE_DIR = os.path.join(HERE, ".fontcache")
# 원본 SVG 의 굵은 '음' — 작은 아이콘에서도 읽히도록 Noto Sans KR 700 을 쓴다
FONT_URL = "https://fonts.gstatic.com/s/notosanskr/v40/PbyxFmXiEBPT4ITbgNA5Cgms3VYcOA-vvnIzzg01eLQ.ttf"
FONT_PATH = os.path.join(CACHE_DIR, "NotoSansKR-700.ttf")

FONT_FALLBACKS = [
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
]


def ensure_font():
    if os.path.exists(FONT_PATH) and os.path.getsize(FONT_PATH) > 100000:
        return FONT_PATH
    os.makedirs(CACHE_DIR, exist_ok=True)
    try:
        from urllib.request import urlopen
        with urlopen(FONT_URL, timeout=60) as r, open(FONT_PATH, "wb") as f:
            f.write(r.read())
        print("downloaded", FONT_PATH)
    except Exception as e:
        print("font download failed:", e)
        return None
    return FONT_PATH if os.path.exists(FONT_PATH) else None


def load_font(size):
    path = ensure_font()
    candidates = ([path] if path else []) + FONT_FALLBACKS
    for p in candidates:
        if p and os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()


def glyph_patch(char, size_px, fill, stroke):
    """글자를 꽉 찬 bbox 이미지로 그려 돌려준다 (크기 맞춤용)."""
    font = load_font(size_px)
    pad = int(size_px * 0.5)
    canvas = Image.new("RGBA", (size_px * 2 + pad * 2, size_px * 2 + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    d.text((pad, pad), char, font=font, fill=fill, anchor="la",
           stroke_width=stroke, stroke_fill=fill)
    bbox = canvas.getbbox()
    return canvas.crop(bbox) if bbox else canvas


def draw_art(scale=1.0):
    """SVG(128x128) 좌표계를 scale 배로 그린 아이콘 이미지."""
    size = W
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    k = size / 128.0 * scale          # SVG 단위 -> 픽셀
    off = (size - 128.0 * k) / 2.0    # 확대/축소 시 가운데 정렬

    def box(x, y, w, h):
        return [off + x * k, off + y * k, off + (x + w) * k, off + (y + h) * k]

    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=28 * k, fill=PURPLE)

    # 흰 달력 몸통
    d.rounded_rectangle(box(20, 30, 88, 78), radius=14 * k, fill=WHITE)
    # 위쪽 보라 띠 (위 모서리만 둥글게)
    d.rounded_rectangle(box(20, 30, 88, 24), radius=14 * k, fill=PURPLE_LIGHT,
                        corners=(True, True, False, False))

    # '음' — 원본 SVG 와 같이 띠 아래 흰 영역 가운데 (글자 높이 약 30/128)
    target_h = 30 * k
    stroke = 0
    patch = glyph_patch("음", int(60 * k), PURPLE, stroke)
    ratio = target_h / patch.height
    patch = patch.resize((max(1, int(patch.width * ratio)), max(1, int(target_h))), Image.LANCZOS)
    px = int(off + 64 * k - patch.width / 2)
    py = int(off + 79 * k - patch.height / 2)
    img.alpha_composite(patch, (px, py))

    return img


def save(img, out, size):
    img.resize((size, size), Image.LANCZOS).save(out, "PNG", optimize=True)
    print("wrote", out, size)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    art = draw_art(1.0)

    save(art, os.path.join(here, "icon-512.png"), 512)
    save(art, os.path.join(here, "icon-192.png"), 192)
    save(art, os.path.join(here, "apple-touch-icon.png"), 180)

    # maskable: 바탕은 꽉 채우고 그림은 안전 영역 안으로
    maskable = Image.new("RGBA", (W, W), PURPLE + (255,))
    maskable.alpha_composite(draw_art(0.70))
    save(maskable, os.path.join(here, "icon-maskable-512.png"), 512)


if __name__ == "__main__":
    main()
