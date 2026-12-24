#!/usr/bin/env python3
"""Add a word to the notebook, then rebuild index.html.

python3 addword.py 전송 傳送 "send, transmit" \
    --usage "회의 자료를 팀장님께 전송했습니다." --usage-en "I sent the materials to the team lead." \
    --tag work --gloss "傳=전할 전;送=보낼 송"

Glosses are looked up from earlier words / roots; pass --gloss for any new character.
Hanja must be 1 character per Hangul syllable, e.g. 백과사전 百科事典.
"""
import argparse, json, os, re, subprocess, sys, datetime

H = os.path.dirname(os.path.abspath(__file__))

def load(p):
    return json.load(open(os.path.join(H, p), encoding="utf-8"))

ap = argparse.ArgumentParser()
ap.add_argument("ko")
ap.add_argument("hanja")
ap.add_argument("en")
ap.add_argument("--usage", required=True)
ap.add_argument("--usage-en", required=True)
ap.add_argument("--tag", default="work", choices=["work", "life", "study"])
ap.add_argument("--gloss", default="", help='"字=뜻;字=뜻" for characters not seen before')
ap.add_argument("--date", default=datetime.date.today().isoformat())
ap.add_argument("--native", action="store_true", help="pure Korean word, no hanja")
ap.add_argument("--mixed", action="store_true", help="hanja covers only the leading syllables (신선하다 新鮮하다)")
a = ap.parse_args()

roots = load("roots.json")
words = load("words.json")
by_char = {r["char"]: r for r in roots}

syl = re.sub(r"\s", "", a.ko)
if a.native or a.hanja == "-":
    hj = ""
else:
    hj = re.sub(r"[\s()]", "", a.hanja)
    if len(hj) > len(syl):
        sys.exit(f"✗ more hanja than syllables: {syl} ({len(syl)}) vs {hj} ({len(hj)})")
    if len(hj) < len(syl) and not a.mixed:
        sys.exit(f"✗ syllable/hanja count differs: {syl} ({len(syl)}) vs {hj} ({len(hj)}) — pass --mixed if the last syllable(s) are pure Korean (하다, 히다)")

gloss = {}
for w in words:
    for p in w["parts"]:
        gloss[p["ch"]] = p["gloss"]
for r in roots:
    gloss.setdefault(r["char"], r["name"])
for pair in a.gloss.split(";"):
    if "=" in pair:
        k, v = pair.split("=", 1)
        gloss[k.strip()] = v.strip()

missing = [c for c in hj if c not in gloss]
if missing:
    sys.exit("✗ no gloss for " + " ".join(missing) + " — add them with --gloss '字=뜻'")

if any(w["ko"] == a.ko and w["hanja"] == hj for w in words):
    sys.exit(f"✗ {a.ko} {hj or '(고유어)'} is already in the notebook")

parts = [{"ch": c, "syl": s, "gloss": gloss[c], "root": by_char[c]["no"] if c in by_char else None}
         for c, s in zip(hj, syl)]
entry = {"ko": a.ko, "hanja": hj, "en": a.en, "parts": parts,
         "usage": a.usage, "usage_en": a.usage_en, "tag": a.tag, "date": a.date}
words.append(entry)
json.dump(words, open(os.path.join(H, "words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, os.path.join(H, "site.py")], check=True)
print(f"✓ added {a.ko} {hj or '(고유어)'} — {len(words)} words")
