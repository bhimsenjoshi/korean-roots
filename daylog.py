#!/usr/bin/env python3
"""Day-wise progress log for the Korean SRS.

Sources of truth:
  - korean.db        : cards (created), reviews (ts, q), mistakes (ts)
  - daily/<date>.md  : narrative session notes written by the tutor

Output: progress-log.md — one section per study day, newest day last,
preceded by a summary (days studied, streak, reviews, retention, top mistakes).

Usage:
  python3 daylog.py              # regenerate progress-log.md
  python3 daylog.py --days 7     # also print the last 7 days to stdout
  python3 daylog.py --print      # print only, don't write the file
"""
import argparse
import datetime as dt
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path

HOME = Path(__file__).resolve().parent
DB = HOME / "korean.db"
DAILY = HOME / "daily"
OUT = HOME / "progress-log.md"


def load():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    cards = {r["id"]: dict(r) for r in con.execute("select * from cards")}
    reviews = [dict(r) for r in con.execute("select * from reviews order by ts")]
    mistakes = [dict(r) for r in con.execute("select * from mistakes order by ts")]
    con.close()
    return cards, reviews, mistakes


def day_of(ts):
    return (ts or "")[:10]


def build(cards, reviews, mistakes):
    added = defaultdict(list)
    for c in cards.values():
        added[day_of(c["created"])].append(c)
    revs = defaultdict(list)
    for r in reviews:
        revs[day_of(r["ts"])].append(r)
    mist = defaultdict(list)
    for m in mistakes:
        mist[day_of(m["ts"])].append(m)
    days = sorted(set(added) | set(revs) | set(mist) | {d.stem for d in DAILY.glob("*.md") if d.stem[:2] == "20"})
    return days, added, revs, mist


def retention(revs):
    qs = [r["q"] for day in revs for r in revs[day]]
    if not qs:
        return None
    return round(100 * sum(1 for q in qs if q >= 3) / len(qs)), len(qs)


def streak(days):
    if not days:
        return 0
    d = dt.date.fromisoformat(days[-1])
    have = {dt.date.fromisoformat(x) for x in days}
    n = 0
    while d in have:
        n += 1
        d -= dt.timedelta(days=1)
    return n


def render(cards, reviews, mistakes):
    days, added, revs, mist = build(cards, reviews, mistakes)
    ret = retention(revs)
    out = ["# Korean — day-wise log", ""]
    out.append(f"_Generated {dt.datetime.now():%Y-%m-%d %H:%M} · source: korean.db + daily/_")
    out.append("")
    out.append("## Summary")
    out.append(f"- Study days logged: **{len(days)}** · current streak: **{streak(days)}** day(s)")
    out.append(f"- Cards: **{len(cards)}** total · reviews recorded: **{len(reviews)}**")
    if ret:
        out.append(f"- Retention (q>=3): **{ret[0]}%** over {ret[1]} reviews")
    else:
        out.append("- Retention: no reviews yet")
    kinds = Counter(m["kind"] for day in mist for m in mist[day])
    if kinds:
        out.append("- Mistake kinds: " + ", ".join(f"{k} ×{v}" for k, v in kinds.most_common()))
    out.append("")
    for day in days:
        note = DAILY / f"{day}.md"
        out.append(f"## {day}")
        if note.exists():
            body = note.read_text(encoding="utf-8").strip().splitlines()
            if body and body[0].startswith("# "):  # drop the note's own date heading
                body = body[1:]
            body = [("### " + ln[3:] if ln.startswith("## ") else ln) for ln in body]
            out.append("\n".join(body).strip())
        else:
            out.append("_(no tutor note for this day)_")
        if added[day]:
            out.append(f"- Cards added: {len(added[day])} — " + ", ".join(c["ko"] for c in added[day]))
        if revs[day]:
            bits = []
            for r in revs[day]:
                ko = cards.get(r["card_id"], {}).get("ko", f"id{r['card_id']}")
                bits.append(f"{ko} q{r['q']}→{r['new_interval']}d")
            out.append(f"- Reviewed: {len(revs[day])} — " + " · ".join(bits))
        if mist[day]:
            for m in mist[day]:
                out.append(f"- ❌ {m['wrong']} → ✅ {m['right']} _({m['kind']})_")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=0, help="print last N days after regenerating")
    ap.add_argument("--print", action="store_true", help="print only, don't write progress-log.md")
    a = ap.parse_args()
    text = render(*load())
    if not a.print:
        OUT.write_text(text, encoding="utf-8")
        print(f"wrote {OUT} ({len(text)} chars)")
    if a.print or a.days:
        print(text if a.days == 0 else "\n".join(text.splitlines()[:40]))


if __name__ == "__main__":
    main()
