#!/usr/bin/env python3
"""Live Korean progress dashboard for Bhim.

  python3 dashboard.py --write     # write progress.html (one-shot, e.g. to send on Telegram)
  python3 dashboard.py --serve     # serve at http://127.0.0.1:8787  (HTML regenerated per load)

Data sources: korean.db (cards / reviews / mistakes) + daily/<date>.md (tutor notes).
"""
import argparse
import datetime as dt
import html
import re
import sqlite3
from collections import Counter, defaultdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import daylog

HOME = Path(__file__).resolve().parent
DB = HOME / "korean.db"
DAILY = HOME / "daily"
OUT = HOME / "progress.html"
PORT = 8787

UNITS = {
    1: "한글 + first contact", 2: "인사말 / greetings", 3: "Identity (저는 …입니다)",
    4: "Core particles", 5: "Numbers (sino + native)", 6: "Past + negation",
    7: "Place & direction", 8: "Requests at work (-(으)세요)", 9: "Future & plans",
    10: "Honorifics (-(으)시-, titles)", 11: "Connectors", 12: "Workplace set pieces",
}


def due_cards():
    today = dt.date.today().isoformat()
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute(
        "select * from cards where suspended=0 and due<=? order by (due<?) desc, lapses desc, due asc",
        (today, today))]
    con.close()
    return rows


def esc(s):
    return html.escape(str(s if s is not None else ""))


def md(s):
    """escape + resolve **bold** (tutor notes use light markdown)."""
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(s))


def render_html():
    cards, reviews, mistakes = daylog.load()
    days, added, revs, mist = daylog.build(cards, reviews, mistakes)
    ret = daylog.retention(revs)
    streak = daylog.streak(days)
    due = due_cards()
    qs = [r["q"] for day in revs for r in revs[day]]
    avg_q = round(sum(qs) / len(qs), 2) if qs else 0

    unit_counts = Counter(c["unit"] for c in cards.values())
    unit_done = Counter()
    for c in cards.values():
        if c["reps"] and c["interval_days"] >= 1:
            unit_done[c["unit"]] += 1

    p = []
    p.append(f"""<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>한국어 진행 상황 — Bhim</title>
<style>
:root{{--bg:#0f1115;--card:#171a21;--ink:#e8eaf0;--dim:#9aa3b2;--ok:#4ade80;--bad:#f87171;--acc:#60a5fa;--line:#262b36}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 -apple-system,"Noto Sans KR","Malgun Gothic",system-ui,sans-serif;padding:18px 14px 60px}}
h1{{font-size:20px;margin:0 0 2px}} h2{{font-size:16px;margin:26px 0 8px;color:var(--acc)}}
.sub{{color:var(--dim);font-size:13px;margin-bottom:16px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:10px}}
.box{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px}}
.box b{{display:block;font-size:24px;line-height:1.2}} .box span{{color:var(--dim);font-size:12px}}
.day{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:10px 0}}
.day h3{{margin:0 0 6px;font-size:15px}} .day h4{{margin:10px 0 4px;font-size:13px;color:var(--acc);text-transform:uppercase;letter-spacing:.04em}}
ul{{margin:4px 0 0;padding-left:18px}} li{{margin:2px 0}}
.bad{{color:var(--bad)}} .ok{{color:var(--ok)}} .dim{{color:var(--dim)}}
table{{width:100%;border-collapse:collapse;font-size:14px}} td,th{{padding:5px 6px;border-bottom:1px solid var(--line);text-align:left}}
.bar{{height:7px;background:#222734;border-radius:4px;overflow:hidden;margin-top:4px}}
.bar>i{{display:block;height:100%;background:var(--acc)}}
.pill{{display:inline-block;font-size:11px;padding:1px 7px;border-radius:99px;background:#232936;color:var(--dim);margin-left:6px}}
</style></head><body>
<h1>한국어 진행 상황</h1>
<div class="sub">Bhim · generated {dt.datetime.now():%Y-%m-%d %H:%M} · unit 8 — requests at work</div>
<div class="grid">
  <div class="box"><b>{len(days)}</b><span>study days</span></div>
  <div class="box"><b>{streak}</b><span>day streak</span></div>
  <div class="box"><b>{len(cards)}</b><span>cards</span></div>
  <div class="box"><b>{len(reviews)}</b><span>reviews</span></div>
  <div class="box"><b>{f"{ret[0]}%" if ret else "—"}</b><span>retention</span></div>
  <div class="box"><b>{len(due)}</b><span>due now</span></div>
</div>""")

    kinds = Counter(m["kind"] for day in mist for m in mist[day])
    p.append("<h2>Mistake types</h2><div class='grid'>")
    for k, v in kinds.most_common():
        p.append(f"<div class='box'><b>{v}</b><span>{esc(k)}</span></div>")
    p.append("</div>")

    p.append("<h2>Units</h2>")
    for u in sorted(UNITS):
        total = unit_counts.get(u, 0)
        done = unit_done.get(u, 0)
        pct = int(100 * done / total) if total else 0
        p.append(f"<div style='margin:7px 0'><div style='font-size:14px'>{u}. {esc(UNITS[u])}"
                 f"<span class='pill'>{done}/{total}</span></div><div class='bar'><i style='width:{pct}%'></i></div></div>")

    if due:
        p.append("<h2>Due now</h2><table><tr><th>한국어</th><th>English</th><th>tag</th></tr>")
        for c in due[:40]:
            p.append(f"<tr><td>{esc(c['ko'])}</td><td class='dim'>{esc(c['en'])}</td><td class='dim'>{esc(c['tag'])}</td></tr>")
        p.append("</table>")

    p.append("<h2>Day by day</h2>")
    for day in reversed(days):
        note = DAILY / f"{day}.md"
        p.append(f"<div class='day'><h3>{esc(day)}[/]</h3>")
        if note.exists():
            body = note.read_text(encoding="utf-8").strip().splitlines()
            if body and body[0].startswith("# "):
                body = body[1:]
            for ln in body:
                if ln.startswith("## "):
                    p.append(f"<h4>{md(ln[3:])}</h4>")
                elif ln.strip().startswith("- "):
                    p.append(f"<div>• {md(ln.strip()[2:])}</div>")
                elif ln.strip():
                    p.append(f"<div>{md(ln.strip())}</div>")
        if revs[day]:
            bits = " · ".join(
                f"{esc(cards.get(r['card_id'], {}).get('ko', 'id' + str(r['card_id'])))} q{r['q']}"
                for r in revs[day])
            p.append(f"<h4>Reviews ({len(revs[day])})</h4><div class='dim'>{bits}</div>")
        if mist[day]:
            p.append("<h4>Corrections</h4>")
            for m in mist[day]:
                p.append(f"<div><span class='bad'>❌ {esc(m['wrong'])}</span> → "
                         f"<span class='ok'>✅ {esc(m['right'])}</span> <span class='dim'>({esc(m['kind'])})</span></div>")
        if added[day]:
            p.append(f"<h4>Cards added ({len(added[day])})</h4><div class='dim'>"
                     + esc(", ".join(c["ko"] for c in added[day])) + "</div>")
        p.append("</div>")

    p.append(f"<div class='sub' style='margin-top:22px'>avg review q {avg_q} · sources: korean.db, daily/*.md · "
             f"<code>python3 dashboard.py --serve</code></div></body></html>")
    return "\n".join(p).replace("[/]", "")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = render_html().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="write progress.html once")
    ap.add_argument("--serve", action="store_true", help="serve on 127.0.0.1:%d" % PORT)
    a = ap.parse_args()
    if a.serve:
        print(f"serving http://127.0.0.1:{PORT} (regenerates per request)")
        ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    else:
        OUT.write_text(render_html(), encoding="utf-8")
        print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
