from PIL import Image, ImageDraw, ImageFont
import math, os

KR = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
OUT = "hotdeal/assets"
os.makedirs(OUT, exist_ok=True)

NAVY = (23, 26, 43)
NAVY2 = (45, 38, 84)
YELLOW = (255, 212, 59)
WHITE = (255, 255, 255)
SOFT = (201, 205, 224)


def gradient(w, h, c1, c2, glow=True):
    img = Image.new("RGB", (w, h), c1)
    px = img.load()
    for y in range(h):
        for x in range(0, w, 1):
            t = (x / w * 0.55 + y / h * 0.45)
            r = int(c1[0] + (c2[0] - c1[0]) * t)
            g = int(c1[1] + (c2[1] - c1[1]) * t)
            b = int(c1[2] + (c2[2] - c1[2]) * t)
            px[x, y] = (r, g, b)
    if glow:
        glow_img = Image.new("RGB", (w, h), (0, 0, 0))
        gd = ImageDraw.Draw(glow_img)
        cx, cy, rad = int(w * 0.86), int(h * 0.08), int(w * 0.30)
        for i in range(rad, 0, -2):
            a = (1 - i / rad) ** 2
            gd.ellipse([cx - i, cy - i, cx + i, cy + i],
                       fill=(int(YELLOW[0] * a * 0.55), int(YELLOW[1] * a * 0.48), int(YELLOW[2] * a * 0.16)))
        img = Image.blend(img, Image.blend(img, glow_img, 0.85), 0.35)
    return img


def text_len(draw, txt, font):
    b = draw.textbbox((0, 0), txt, font=font)
    return b[2] - b[0], b[3] - b[1]


def centered(draw, box, txt, font, fill, stroke=0, stroke_fill=None):
    x0, y0, x1, y1 = box
    w, h = text_len(draw, txt, font)
    x = x0 + (x1 - x0 - w) / 2
    y = y0 + (y1 - y0 - h) / 2 - h * 0.12
    draw.text((x, y), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)


# ---------------- OG image 1200x630 ----------------
W, H = 1200, 630
img = gradient(W, H, NAVY, NAVY2)
d = ImageDraw.Draw(img)

# decorative dotted tags on the right
def tag(cx, cy, size, rot, color, alpha=255):
    layer = Image.new("RGBA", (size * 3, size * 3), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    s = size
    o = size
    ld.rounded_rectangle([o, o, o + s, o + s * 0.72], radius=s * 0.14, fill=color + (alpha,))
    ld.ellipse([o + s * 0.13, o + s * 0.16, o + s * 0.31, o + s * 0.34], fill=(23, 26, 43, alpha))
    ld.rounded_rectangle([o + s * 0.40, o + s * 0.28, o + s * 0.86, o + s * 0.36], radius=s * 0.04,
                         fill=(255, 255, 255, int(alpha * 0.75)))
    ld.rounded_rectangle([o + s * 0.40, o + s * 0.46, o + s * 0.70, o + s * 0.54], radius=s * 0.04,
                         fill=(255, 255, 255, int(alpha * 0.45)))
    layer = layer.rotate(rot, resample=Image.BICUBIC, expand=False)
    img.paste(layer, (int(cx - size * 1.5), int(cy - size * 1.5)), layer)

tag(1062, 232, 196, 14, (255, 92, 78), 235)
tag(1148, 496, 132, -12, (80, 140, 255), 220)

# pill
f_kick = ImageFont.truetype(KR, 30)
pill_txt = "HOT DEAL  ·  매일 갱신"
pw, ph = text_len(d, pill_txt, f_kick)
px_, py_ = 88, 92
d.rounded_rectangle([px_, py_, px_ + pw + 52, py_ + ph + 38], radius=(ph + 38) // 2, fill=YELLOW)
d.text((px_ + 26, py_ + 13), pill_txt, font=f_kick, fill=NAVY)

# title
f_title = ImageFont.truetype(KR, 118)
d.text((84, 196), "오늘의 핫딜", font=f_title, fill=WHITE, stroke_width=3, stroke_fill=WHITE)

# subtitle
f_sub = ImageFont.truetype(KR, 40)
d.text((90, 356), "쿠팡 · 토스쇼핑 생활용품 특가만 골라 담았어요", font=f_sub, fill=SOFT)

# rule + url
d.line([(92, 452), (92 + 120, 452)], fill=YELLOW, width=6)
f_url = ImageFont.truetype(KR, 30)
d.text((90, 484), "sonamusl.github.io/hotdeal", font=f_url, fill=(150, 156, 180))

img.save(os.path.join(OUT, "og.png"), optimize=True)

# ---------------- icons ----------------
def icon(size, path):
    ic = gradient(size, size, NAVY, NAVY2, glow=True).convert("RGBA")
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * 0.22), fill=255)
    ic.putalpha(mask)
    idd = ImageDraw.Draw(ic)
    # tag shape
    s = size * 0.52
    x0 = size * 0.24
    y0 = size * 0.22
    idd.rounded_rectangle([x0, y0, x0 + s, y0 + s * 0.9], radius=size * 0.05, fill=YELLOW)
    idd.ellipse([x0 + s * 0.12, y0 + s * 0.14, x0 + s * 0.30, y0 + s * 0.32], fill=NAVY)
    idd.rounded_rectangle([x0 + s * 0.40, y0 + s * 0.36, x0 + s * 0.84, y0 + s * 0.46], radius=size * 0.015,
                          fill=(60, 55, 100))
    idd.rounded_rectangle([x0 + s * 0.40, y0 + s * 0.58, x0 + s * 0.68, y0 + s * 0.68], radius=size * 0.015,
                          fill=(60, 55, 100))
    ic.save(path, optimize=True)

icon(192, os.path.join(OUT, "icon-192.png"))
icon(180, os.path.join(OUT, "icon-180.png"))

print("done")
