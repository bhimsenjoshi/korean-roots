#!/usr/bin/env python3
"""Render a 'sound map' — one syllable, every common hanja, one chart.

Usage:  python3 soundmap.py          # render every entry in sounds.json
        python3 soundmap.py 전
Output: posters/chart-<rom>.png
"""
import json, math, os, sys
from PIL import Image, ImageDraw, ImageFont

HOME = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
BG, CARD, TXT, MUTED, DIM = "#0f1720", "#18232f", "#f3f0e9", "#8fa2b2", "#6c7f90"
NOTO = "/usr/share/fonts/opentype/noto/"
KR = 1

def serif(size): return ImageFont.truetype(NOTO + "NotoSerifCJK-Bold.ttc", size, index=KR)
def sans(size):  return ImageFont.truetype(NOTO + "NotoSansCJK-Regular.ttc", size, index=KR)
def bold(size):  return ImageFont.truetype(NOTO + "NotoSansCJK-Bold.ttc", size, index=KR)

def mix(hexcol, hexbg, t):
    a = [int(hexcol[i:i+2], 16) for i in (1, 3, 5)]
    b = [int(hexbg[i:i+2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(b[i] + (a[i] - b[i]) * t) for i in range(3))

def fit(d, text, font, maxw):
    while font.size > 10 and d.textlength(text, font=font) > maxw:
        font = font.font_variant(size=font.size - 2)
    return font

BW, BH = 240, 178          # node box
CX, CY = 540, 745          # hub centre
RX, RY = 392, 425          # ring radii

def render(s):
    acc = s["nodes"][0]["accent"] if s["nodes"] else "#5ec8a8"
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # header
    d.text((72, 50), "소리 지도  ·  SOUND MAP", font=bold(30), fill=acc)
    tag = s["rom"].upper()
    d.text((W - 72 - d.textlength(tag, font=bold(30)), 50), tag, font=bold(30), fill=DIM)
    d.text((72, 94), s["date"], font=sans(26), fill=DIM)
    d.text((72, 136), s["title"], font=bold(54), fill=TXT)

    # faint ring
    d.ellipse([CX - RX, CY - RY, CX + RX, CY + RY], outline="#1c2836", width=2)

    n = len(s["nodes"])
    spots = []
    for k in range(n):
        a = math.radians(-90 + 360 * k / n)
        spots.append((CX + RX * math.cos(a), CY + RY * math.sin(a)))

    # spokes from hub to each node (drawn first, boxes cover the ends)
    for (x, y), nd in zip(spots, s["nodes"]):
        d.line([CX, CY, x, y], fill=mix(nd["accent"], BG, 0.35), width=5)

    # hub
    hr = 128
    d.ellipse([CX - hr, CY - hr, CX + hr, CY + hr], fill=CARD, outline=acc, width=5)
    hf = serif(132)
    bb = d.textbbox((0, 0), s["syl"], font=hf)
    d.text((CX - (bb[2] - bb[0]) / 2 - bb[0], CY - 78 - bb[1]), s["syl"], font=hf, fill=TXT)
    rw = d.textlength(s["rom"], font=sans(30))
    d.text((CX - rw / 2, CY + 60), s["rom"], font=sans(30), fill=MUTED)

    # nodes
    for (x, y), nd in zip(spots, s["nodes"]):
        x0, y0 = x - BW / 2, y - BH / 2
        d.rounded_rectangle([x0, y0, x0 + BW, y0 + BH], radius=22, fill=CARD)
        if nd.get("own"):
            d.rounded_rectangle([x0, y0, x0 + BW, y0 + BH], radius=22, outline=nd["accent"], width=4)
        d.rectangle([x0 + 14, y0 + 16, x0 + 18, y0 + BH - 16], fill=nd["accent"])
        ch = serif(74)
        d.text((x0 + 30, y0 + 16), nd["char"], font=ch, fill=nd["accent"])
        d.text((x0 + 32, y0 + BH - 46), nd["name"], font=sans(18), fill=DIM)
        # right column
        tx = x0 + BW - 16
        d.text((tx, y0 + 26), nd["en"], font=fit(d, nd["en"], bold(22), BW - 150), fill=TXT, anchor="ra")
        d.text((tx, y0 + 62), nd["word"], font=bold(30), fill=nd["accent"], anchor="ra")
        d.text((tx, y0 + 100), nd["hanja"], font=sans(20), fill=DIM, anchor="ra")

    # footer note
    if s.get("foot"):
        ff = fit(d, s["foot"], sans(22), W - 144)
        d.text((72, H - 104), s["foot"], font=ff, fill=DIM)
    d.text((72, H - 58), "김세인 · 한국어 어근 노트", font=sans(22), fill=DIM)

    out = os.path.join(HOME, "posters", "chart-%s.png" % s["rom"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out)
    return out

def main():
    data = json.load(open(os.path.join(HOME, "sounds.json"), encoding="utf-8"))
    if isinstance(data, dict):
        data = [data]
    want = sys.argv[1:]
    for s in data:
        if want and s["syl"] not in want and s["rom"] not in want:
            continue
        print(render(s))

if __name__ == "__main__":
    main()
