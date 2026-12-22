#!/usr/bin/env python3
"""Build index.html (repo root) — a single-file gallery of the root posters, ready to host.

Usage: python3 gallery.py     (run after poster.py when a root is added)
"""
import json, os

HOME = os.path.dirname(os.path.abspath(__file__))
roots = json.load(open(os.path.join(HOME, "roots.json"), encoding="utf-8"))

cards = []
for r in roots:
    words = "".join(
        f'<li><b>{w["ko"]}</b> <span>{w["hanja"]}</span> {w["en"]}</li>' for w in r["words"]
    )
    cards.append(f"""
  <article class="card" id="r{r['no']}">
    <img src="posters/{r['no']:02d}-{r['rom']}.png" alt="{r['syl']} {r['char']} root poster" loading="lazy">
    <div class="meta">
      <h2><span class="ch">{r['char']}</span> {r['syl']} <em>{r['rom']}</em></h2>
      <p class="mean">{r['mean']}</p>
      <ul>{words}</ul>
    </div>
  </article>""")

maps = ""
try:
    _s = json.load(open(os.path.join(HOME, "sounds.json"), encoding="utf-8"))
    _s = [_s] if isinstance(_s, dict) else _s
    maps = "".join(
        f'''<figure class="map"><img src="posters/chart-{m['rom']}.png" alt="{m['syl']} sound map"><figcaption>
        <b>{m['title']}</b> — {m['sub']} ({len(m['nodes'])} hanja)</figcaption></figure>'''
        for m in _s
    )
except FileNotFoundError:
    pass

html = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>한자 어근 노트 · Korean roots</title>
<style>
  :root {{ --bg:#0f1720; --card:#18232f; --txt:#f3f0e9; --muted:#8fa2b2; --dim:#6c7f90; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--txt);
    font:16px/1.6 -apple-system,BlinkMacSystemFont,"Noto Sans KR","Segoe UI",sans-serif; }}
  .wrap {{ max-width:1100px; margin:0 auto; padding:48px 22px 80px; }}
  header h1 {{ font-size:30px; margin:0 0 6px; letter-spacing:-.01em; }}
  header p {{ color:var(--muted); margin:0 0 34px; max-width:60ch; }}
  .grid {{ display:grid; gap:26px; grid-template-columns:repeat(auto-fill,minmax(320px,1fr)); }}
  .card {{ background:var(--card); border-radius:20px; overflow:hidden; }}
  .card img {{ display:block; width:100%; height:auto; }}
  .meta {{ padding:18px 20px 22px; }}
  .meta h2 {{ margin:0 0 2px; font-size:20px; }}
  .meta h2 .ch {{ font-size:24px; margin-right:6px; }}
  .meta h2 em {{ color:var(--dim); font-style:normal; font-weight:400; font-size:15px; }}
  .mean {{ margin:0 0 12px; color:var(--muted); }}
  .meta ul {{ margin:0; padding:0; list-style:none; font-size:14px; }}
  .meta li {{ color:var(--txt); opacity:.9; }}
  .meta li span {{ color:var(--dim); }}
  .map {{ margin:0 0 30px; }}
  .map img {{ display:block; width:100%; border-radius:20px; }}
  .map figcaption {{ margin-top:10px; color:var(--muted); font-size:14px; }}
  .map figcaption b {{ color:var(--txt); }}
  footer {{ margin-top:44px; color:var(--dim); font-size:13px; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>한자 어근 노트</h1>
    <p>One root a week, four words each. Every root is checked against 표준국어대사전 before it lands here.</p>
  </header>
  {maps}
  <div class="grid">{''.join(cards)}
  </div>
  <footer>{len(roots)} roots · 김세인 · 2026</footer>
</div>
</body>
</html>
"""
out = os.path.join(HOME, "index.html")
open(out, "w", encoding="utf-8").write(html)
print("wrote", out)
