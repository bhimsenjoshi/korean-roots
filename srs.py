#!/usr/bin/env python3
"""Tiny SM-2 spaced-repetition store for the Korean tutor profile.

Data: ``korean.db`` next to this script (SQLite, stdlib only).

Commands
--------
  due [--limit N] [--tag TAG] [--all]
      JSON list of cards to review now (due <= today), hardest first.
  add --ko TEXT --en TEXT [--tag vocab|particle|grammar|phrase|number]
      [--unit N] [--note TEXT]
      Add a card. Duplicate korean+tag is refused (prints existing id).
  grade --id N --q 0..5
      SM-2 update. q<3 = lapse (relearn tomorrow). Prints the new schedule.
  mistake --wrong TEXT --right TEXT [--kind grammar|vocab|particle|spelling|word-order]
      [--note TEXT]
      Append to the mistake journal (feeds the weekly report).
  stats
      JSON: totals, due today, retention 30d, worst tags, top mistakes.
  journal [--limit N]
      Recent mistakes, newest first.
"""

import argparse
import json
import os
import sqlite3
import sys
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "korean.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS cards (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ko TEXT NOT NULL,
    en TEXT NOT NULL,
    tag TEXT NOT NULL DEFAULT 'vocab',
    unit INTEGER,
    note TEXT,
    created TEXT NOT NULL,
    reps INTEGER NOT NULL DEFAULT 0,
    lapses INTEGER NOT NULL DEFAULT 0,
    ef REAL NOT NULL DEFAULT 2.5,
    interval_days INTEGER NOT NULL DEFAULT 0,
    due TEXT NOT NULL,
    suspended INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    card_id INTEGER NOT NULL,
    ts TEXT NOT NULL,
    q INTEGER NOT NULL,
    prev_interval INTEGER,
    new_interval INTEGER
);
CREATE TABLE IF NOT EXISTS mistakes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT NOT NULL,
    kind TEXT,
    wrong TEXT,
    right TEXT,
    note TEXT
);
CREATE INDEX IF NOT EXISTS ix_cards_due ON cards(due, suspended);
CREATE INDEX IF NOT EXISTS ix_reviews_card ON reviews(card_id, ts);
"""


def connect() -> sqlite3.Connection:
    fresh = not os.path.exists(DB)
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    if fresh:
        con.commit()
    return con


def today() -> str:
    return date.today().isoformat()


def row_to_card(r) -> dict:
    d = dict(r)
    d["overdue_days"] = (date.today() - date.fromisoformat(d["due"])).days
    return d


def cmd_due(args) -> int:
    con = connect()
    q = "SELECT * FROM cards WHERE suspended = 0"
    params: list = []
    if not args.all:
        q += " AND due <= ?"
        params.append(today())
    if args.tag:
        q += " AND tag = ?"
        params.append(args.tag)
    # Hardest first: most lapses, then most overdue, then lowest ease.
    q += " ORDER BY lapses DESC, due ASC, ef ASC LIMIT ?"
    params.append(args.limit)
    rows = [row_to_card(r) for r in con.execute(q, params)]
    total = con.execute(
        "SELECT COUNT(*) FROM cards WHERE suspended = 0 AND due <= ?", (today(),)
    ).fetchone()[0]
    print(json.dumps({"date": today(), "due_total": total, "returned": len(rows), "cards": rows},
                     ensure_ascii=False, indent=2))
    return 0


def cmd_add(args) -> int:
    con = connect()
    exist = con.execute("SELECT id FROM cards WHERE ko = ? AND tag = ?",
                        (args.ko, args.tag)).fetchone()
    if exist:
        print(f"already exists: id={exist['id']} ({args.ko} / {args.tag})")
        return 1
    cur = con.execute(
        "INSERT INTO cards (ko, en, tag, unit, note, created, due) VALUES (?,?,?,?,?,?,?)",
        (args.ko, args.en, args.tag, args.unit, args.note, today(), today()),
    )
    con.commit()
    print(f"added id={cur.lastrowid}: {args.ko} = {args.en} [{args.tag}]")
    return 0


def cmd_grade(args) -> int:
    con = connect()
    card = con.execute("SELECT * FROM cards WHERE id = ?", (args.id,)).fetchone()
    if not card:
        print(f"no card with id={args.id}", file=sys.stderr)
        return 2
    q = max(0, min(5, args.q))
    reps = card["reps"]
    ef = card["ef"]
    interval = card["interval_days"]
    lapses = card["lapses"]

    if q < 3:
        reps = 0
        lapses += 1
        interval = 1
        ef = max(1.3, ef - 0.2)
        state = "lapse → relearn tomorrow"
    else:
        if reps == 0:
            interval = 1
        elif reps == 1:
            interval = 6
        else:
            interval = max(1, round(interval * ef))
        reps += 1
        ef = ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))
        ef = max(1.3, min(2.8, ef))
        state = f"ok → in {interval}d"
    due = (date.today() + timedelta(days=interval)).isoformat()
    con.execute(
        "UPDATE cards SET reps=?, lapses=?, ef=?, interval_days=?, due=? WHERE id=?",
        (reps, lapses, round(ef, 2), interval, due, args.id),
    )
    con.execute(
        "INSERT INTO reviews (card_id, ts, q, prev_interval, new_interval) VALUES (?,?,?,?,?)",
        (args.id, datetime.now().isoformat(timespec="seconds"), q, card["interval_days"], interval),
    )
    con.commit()
    print(f"id={args.id} {card['ko']} q={q} {state} ef={round(ef,2)} due={due}")
    return 0


def cmd_mistake(args) -> int:
    con = connect()
    con.execute(
        "INSERT INTO mistakes (ts, kind, wrong, right, note) VALUES (?,?,?,?,?)",
        (datetime.now().isoformat(timespec="seconds"), args.kind, args.wrong, args.right, args.note),
    )
    con.commit()
    print("logged mistake")
    return 0


def cmd_journal(args) -> int:
    con = connect()
    rows = [dict(r) for r in con.execute(
        "SELECT ts, kind, wrong, right, note FROM mistakes ORDER BY id DESC LIMIT ?",
        (args.limit,))]
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    return 0


def cmd_stats(args) -> int:
    con = connect()
    total = con.execute("SELECT COUNT(*) FROM cards WHERE suspended = 0").fetchone()[0]
    mature = con.execute(
        "SELECT COUNT(*) FROM cards WHERE suspended = 0 AND interval_days >= 21").fetchone()[0]
    due_now = con.execute(
        "SELECT COUNT(*) FROM cards WHERE suspended = 0 AND due <= ?", (today(),)).fetchone()[0]
    since = (date.today() - timedelta(days=30)).isoformat()
    rv = con.execute(
        "SELECT COUNT(*) n, AVG(q) avg_q, SUM(CASE WHEN q >= 3 THEN 1 ELSE 0 END) ok "
        "FROM reviews WHERE ts >= ?", (since,)).fetchone()
    reviews_30d = rv["n"] or 0
    retention = round(100.0 * (rv["ok"] or 0) / reviews_30d, 1) if reviews_30d else None
    weak = [dict(r) for r in con.execute(
        "SELECT c.tag, COUNT(*) attempts, SUM(CASE WHEN r.q < 3 THEN 1 ELSE 0 END) fails "
        "FROM reviews r JOIN cards c ON c.id = r.card_id WHERE r.ts >= ? "
        "GROUP BY c.tag ORDER BY fails DESC", (since,))]
    top_mistakes = [dict(r) for r in con.execute(
        "SELECT kind, COUNT(*) n FROM mistakes GROUP BY kind ORDER BY n DESC")]
    by_tag = [dict(r) for r in con.execute(
        "SELECT tag, COUNT(*) n FROM cards WHERE suspended = 0 GROUP BY tag ORDER BY n DESC")]
    unit = con.execute("SELECT MAX(unit) FROM cards WHERE unit IS NOT NULL").fetchone()[0]
    print(json.dumps({
        "date": today(), "cards": total, "mature_21d": mature, "due_now": due_now,
        "reviews_30d": reviews_30d, "avg_q_30d": round(rv["avg_q"], 2) if rv["avg_q"] else None,
        "retention_30d_pct": retention, "by_tag": by_tag, "weak_tags": weak,
        "mistake_kinds": top_mistakes, "max_unit": unit,
    }, ensure_ascii=False, indent=2))
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Korean tutor SRS (SM-2)")
    sub = p.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("due", help="cards due now (JSON)")
    d.add_argument("--limit", type=int, default=20)
    d.add_argument("--tag")
    d.add_argument("--all", action="store_true", help="ignore due date; show everything")
    d.set_defaults(fn=cmd_due)

    a = sub.add_parser("add", help="add a card")
    a.add_argument("--ko", required=True)
    a.add_argument("--en", required=True)
    a.add_argument("--tag", default="vocab")
    a.add_argument("--unit", type=int)
    a.add_argument("--note")
    a.set_defaults(fn=cmd_add)

    g = sub.add_parser("grade", help="grade a card 0-5")
    g.add_argument("--id", type=int, required=True)
    g.add_argument("--q", type=int, required=True)
    g.set_defaults(fn=cmd_grade)

    m = sub.add_parser("mistake", help="log an error he made")
    m.add_argument("--wrong", required=True)
    m.add_argument("--right", required=True)
    m.add_argument("--kind", default="grammar")
    m.add_argument("--note")
    m.set_defaults(fn=cmd_mistake)

    j = sub.add_parser("journal", help="recent mistakes")
    j.add_argument("--limit", type=int, default=15)
    j.set_defaults(fn=cmd_journal)

    s = sub.add_parser("stats", help="progress summary (JSON)")
    s.set_defaults(fn=cmd_stats)

    args = p.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
