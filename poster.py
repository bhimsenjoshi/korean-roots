#!/usr/bin/env python3
"""Render one hanja-root poster (1080x1350 PNG) per entry in roots.json.

Usage:  python3 poster.py            # render every root
        python3 poster.py 입 산       # render only these (match on syl or char)
Output: posters/<no>-<rom>.png (repo root, so GitHub Pages serves it)
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

HOME = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
BG = "#0f1720"
CARD = "#18232f"
TXT = "#f3f0e9"
MUTED = "#8fa2b2"
DIM = "#6c7f90"

NOTO = "/usr/share/fonts/opentype/noto/"
KR = 1  # index of the KR face inside the CJK .ttc collections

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

def wrap(d, text, font, maxw):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            line = t
        else:
            if line:
                out.append(line)
            line = w
    if line:
        out.append(line)
    return out

ROW_H, ROW_PITCH = 122, 130

def render(r):
    acc = r["accent"]
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # soft accent wash at the bottom
    for i in range(0, 460, 4):
        d.rectangle([0, H - 460 + i, W, H - 460 + i + 4], fill=mix(acc, BG, 0.06 * (i / 460)))

    # header
    d.text((72, 54), "한자 어근  ·  HANJA ROOT", font=bold(30), fill=acc)
    tag = "ROOT %02d" % r["no"]
    d.text((W - 72 - d.textlength(tag, font=bold(30)), 54), tag, font=bold(30), fill=DIM)
    d.text((72, 98), r["date"], font=sans(28), fill=DIM)

    # giant character
    cf = serif(300)
    cb = d.textbbox((0, 0), r["char"], font=cf)
    cx = 72 + (350 - (cb[2] - cb[0])) // 2 - cb[0]
    cy = 160 - cb[1]
    d.text((cx, cy), r["char"], font=cf, fill=TXT)

    # syllable + reading + meaning (right column)
    rx, sy = 470, 150
    d.text((rx, sy), r["syl"], font=bold(150), fill=acc)
    d.text((rx + d.textlength(r["syl"], font=bold(150)) + 24, sy + 84), r["rom"], font=sans(50), fill=MUTED)
    d.text((rx, sy + 196), r["name"], font=sans(32), fill=DIM)
    d.text((rx, sy + 246), r["mean"], font=fit(d, r["mean"], bold(60), W - rx - 72), fill=TXT)

    # divider + section label
    d.line([72, 506, W - 72, 506], fill="#24323f", width=2)
    d.text((72, 526), "WORDS TO OWN", font=bold(26), fill=DIM)

    # word rows
    y = 566
    for w in r["words"]:
        d.rounded_rectangle([72, y, W - 72, y + ROW_H], radius=22, fill=CARD)
        wx, wy = 106, y + 44
        f, fs = bold(56), bold(34)
        x = wx
        for part, col in ((w["before"], TXT), (w["root"], acc), (w["after"], TXT)):
            if not part:
                continue
            d.text((x, wy), part, font=f, fill=col, anchor="lm")
            x += d.textlength(part, font=f)
        d.text((x + 20, wy + 6), w["hanja"], font=fs, fill=MUTED, anchor="lm")

        nf = sans(24)
        nw = d.textlength(w["note"], font=nf)
        show_note = nw < 400
        avail = (W - 106 - (nw + 40 if show_note else 0)) - wx
        d.text((wx, y + 96), w["en"], font=fit(d, w["en"], sans(28), avail), fill=TXT, anchor="lm")
        if show_note:
            d.text((W - 106 - nw, y + 96), w["note"], font=nf, fill=DIM, anchor="lm")
        y += ROW_PITCH

    y_after_rows = 566 + ROW_PITCH * len(r["words"])

    # caveat strip
    yc = y_after_rows + 6
    if r.get("caveat"):
        d.rounded_rectangle([72, yc, W - 72, yc + 54], radius=14, fill=mix("#f2c14e", BG, 0.14))
        d.text((100, yc + 27), r["caveat"], font=fit(d, r["caveat"], sans(26), W - 72 - 100 - 24),
               fill="#f2c14e", anchor="lm")
        yc += 54

    # hook box, bottom-anchored
    hf = sans(32)
    lines = wrap(d, r["hook"], hf, W - 72 - 72 - 96)[:2]
    boxh = 28 + 42 * len(lines)
    hy = max(yc + 16, H - 100 - boxh)
    d.rounded_rectangle([72, hy, W - 72, hy + boxh], radius=20, fill=mix(acc, BG, 0.13))
    d.rectangle([76, hy + 8, 82, hy + boxh - 8], fill=acc)
    for i, ln in enumerate(lines):
        d.text((112, hy + 16 + 42 * i), ln, font=hf, fill=TXT)

    d.text((72, H - 58), "김세인 · 한국어 어근 노트", font=sans(22), fill=DIM)

    out = os.path.join(HOME, "posters", "%02d-%s.png" % (r["no"], r["rom"]))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out)
    return out

def main():
    roots = json.load(open(os.path.join(HOME, "roots.json"), encoding="utf-8"))
    want = sys.argv[1:]
    if want:
        roots = [r for r in roots if r["syl"] in want or r["char"] in want]
    for r in roots:
        print(render(r))

if __name__ == "__main__":
    main()
