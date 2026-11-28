"""임시 표지 images/cover.webp · 홈 썸네일 images/thumb_ep10.webp (960×540)
캐릭터 팩 그림만 붙여 만든다(새로 그린 인물 없음). 격자·거미줄·자취는 data/rl_run.json 값 그대로.
Genspark 16비트 픽셀아트 표지가 오면 같은 이름으로 바꿔 넣는다(docs/genspark_prompts.md)."""
import json
from PIL import Image, ImageDraw

SRC = "../fruitfly-lab-expressions/images/"
W, H, S = 960, 540, 4                    # 4픽셀 단위로 그려 픽셀풍을 맞춘다
D = json.load(open("data/rl_run.json"))
webs = {tuple(p) for p in D["world"]["webs"]}


def build(thumb=False):
    im = Image.new("RGB", (W, H), (251, 250, 247)); d = ImageDraw.Draw(im)
    ox, oy, u = (470, 485, 44) if not thumb else (520, 490, 46)
    X, Y, Z = (u * .92, -u * .26), (0, -u * .9), (-u * .55, -u * .36)
    P = lambda a, b, c: (ox + a * X[0] + c * Z[0], oy + a * X[1] + b * Y[1] + c * Z[1])
    snap = lambda p: (round(p[0] / S) * S, round(p[1] / S) * S)
    for i in range(7):                   # 바닥 격자
        d.line([snap(P(i, 0, 0)), snap(P(i, 0, 6))], fill=(214, 220, 230), width=2)
        d.line([snap(P(0, 0, i)), snap(P(6, 0, i))], fill=(214, 220, 230), width=2)
    for x in range(7):                   # 격자점
        for y in range(7):
            for z in range(7):
                if (x, y, z) in webs: continue
                px, py = snap(P(x, y, z)); d.rectangle([px - 2, py - 2, px + 1, py + 1], fill=(190, 198, 210))
    q = [snap(P(3, 0, 0)), snap(P(3, 6, 0)), snap(P(3, 6, 6)), snap(P(3, 0, 6))]   # 거미줄 벽
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).polygon(q, fill=(140, 150, 165, 60)); im.paste(ov, (0, 0), ov); d = ImageDraw.Draw(im)
    for i in range(7):
        d.line([snap(P(3, i, 0)), snap(P(3, i, 6))], fill=(160, 168, 180), width=1); d.line([snap(P(3, 0, i)), snap(P(3, 6, i))], fill=(160, 168, 180), width=1)
    gx, gy = snap(P(*D["world"]["gap"])); d.ellipse([gx - 10, gy - 10, gx + 10, gy + 10], fill=(251, 250, 247), outline=(224, 169, 42), width=3)
    if not thumb:                        # 처음 비행(회색, 거미줄에서 끝)
        fp = [snap(P(*p)) for p in D["paths"]["first"]]; d.line(fp, fill=(150, 158, 172), width=S); ex, ey = fp[-1]
        d.line([ex - 8, ey - 8, ex + 8, ey + 8], fill=(228, 87, 46), width=4); d.line([ex + 8, ey - 8, ex - 8, ey + 8], fill=(228, 87, 46), width=4)
    lp = [snap(P(*p)) for p in D["paths"]["learned"]]; d.line(lp, fill=(224, 169, 42), width=S + 2)   # 학습 뒤(금색)
    hx, hy = snap(P(*D["world"]["honey"])); d.ellipse([hx - 26, hy - 26, hx + 26, hy + 26], fill=(250, 226, 160)); d.ellipse([hx - 14, hy - 14, hx + 14, hy + 14], fill=(224, 169, 42), outline=(24, 32, 44), width=3)
    for e, col in (((7.2, 0, 0), (228, 87, 46)), ((0, 7.2, 0), (42, 157, 111)), ((0, 0, 7.2), (31, 143, 214))):
        d.line([snap(P(0, 0, 0)), snap(P(*e))], fill=col, width=S * 2)
    fly = Image.open(SRC + "fruitfly/E19_sparkle_eyes.png").convert("RGBA"); fly.thumbnail((96, 96), Image.LANCZOS)   # 자취 끝의 초파리
    im.paste(fly, (hx + 30, max(8, hy - 70)), fly)
    picks = (("haru/E08_guiding", (12, 300, 230)), ("jupanbot/E16_proud", (760, 300, 190))) if not thumb else (("haru/E08_guiding", (8, 280, 250)),)
    for name, (x, y, sz) in picks:
        f = Image.open(SRC + name + ".png").convert("RGBA"); f.thumbnail((sz, sz * 2), Image.LANCZOS); im.paste(f, (x, y), f)
    d.rectangle([0, 0, W - 1, H - 1], outline=(24, 32, 44), width=S)
    return im


import os, sys
if os.path.exists("images/cover.webp") and "--force" not in sys.argv:   # 2026-11-29 Genspark 그림이 들어감 → 덮어쓰지 않음
    print("Genspark 표지가 있어 건너뜀 (임시판으로 되돌리려면 --force)")
else:
    build().save("images/cover.webp", "WEBP", quality=82, method=6)
    build(thumb=True).save("images/thumb_ep10.webp", "WEBP", quality=82, method=6)
    print("cover · thumb")
