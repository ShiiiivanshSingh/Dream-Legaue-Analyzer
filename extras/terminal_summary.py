import json, csv
from collections import Counter, defaultdict
from datetime import datetime, timezone

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("Asia/Kolkata")
except Exception:
    TZ = timezone.utc

raw = json.load(open("dll_matches.json"))

def pct(a, b):
    return f"{100*a/b:.1f}%" if b else "n/a"

rows = []
for m in raw:
    hom = m.get("Hom")
    us = m["HSc"] if hom else m["ASc"]
    them = m["ASc"] if hom else m["HSc"]
    res = "W" if us > them else "L" if us < them else "D"
    t = datetime.fromtimestamp(int(m["MTm"]), TZ)
    tot = m["UserPossession"] + m["OpponentPossession"]
    rows.append({
        "date": t.strftime("%Y-%m-%d %H:%M"),
        "day": t.strftime("%Y-%m-%d"),
        "opp_id": m.get("OId"),
        "opp": m.get("TNL"),
        "div": m.get("MDI"),
        "home": hom,
        "us": us, "them": them, "res": res,
        "min": m.get("Min"),
        "early": (m.get("Min") or 90) < 90,
        "poss": round(100 * m["UserPossession"] / tot, 1) if tot else None,
        "shots": m.get("UserShots"),
        "sot": m.get("UserShotsOnTarget"),
        "opp_shots": m.get("OpponentShots"),
        "motm": m.get("MOTM"),
        "ugo": len(m.get("UGo", [])),
        "ogo": len(m.get("OGo", [])),
        "ured": m.get("UserRedCards", 0),
        "ored": m.get("OpponentRedCards", 0),
        "pens": (m.get("HPe", 0), m.get("APe", 0)),
        "m": m,
    })
rows.sort(key=lambda r: r["date"])

def line(label, rs):
    c = Counter(r["res"] for r in rs)
    n = len(rs)
    print(f"{label:<22}{n:>4} played  {c['W']}W {c['D']}D {c['L']}L  "
          f"win {pct(c['W'], n)}  (wins/(wins+losses) {pct(c['W'], c['W'] + c['L'])})")

print(f"\nRange: {rows[0]['date']}  to  {rows[-1]['date']}  (India time)")

print("\n== OVERALL ==")
line("all", rows)
line("full 90 mins", [r for r in rows if not r["early"]])
line("ended early", [r for r in rows if r["early"]])
line("home", [r for r in rows if r["home"]])
line("away", [r for r in rows if not r["home"]])
print("goals for/against:", sum(r["us"] for r in rows), "/", sum(r["them"] for r in rows))
print("red cards for/against:", sum(r["ured"] for r in rows), "/", sum(r["ored"] for r in rows))
print("shootout records:", sum(1 for r in rows if r["pens"] != (0, 0)))

print("\n== SCORE vs GOAL LISTS CHECK ==")
bad = [r for r in rows if r["ugo"] != r["us"] or r["ogo"] != r["them"]]
print(f"{len(bad)} of {len(rows)} matches where goal lists do not match the score")
print("  of those, ended early:", sum(1 for r in bad if r["early"]))

print("\n== BY DIVISION ==")
by = defaultdict(list)
for r in rows:
    by[r["div"]].append(r)
for k, rs in sorted(by.items(), key=lambda x: str(x[0])):
    line(f"division {k}", rs)

print("\n== OPPONENTS (top 8 by games) ==")
by = defaultdict(list)
for r in rows:
    by[r["opp_id"]].append(r)
for oid, rs in sorted(by.items(), key=lambda x: -len(x[1]))[:8]:
    name = Counter(r["opp"] for r in rs).most_common(1)[0][0]
    line(f"{name[:18]} {str(oid)[:4]}", rs)

print("\n== POSSESSION BUCKETS ==")
for lo, hi in [(0, 45), (45, 55), (55, 101)]:
    rs = [r for r in rows if r["poss"] is not None and lo <= r["poss"] < hi]
    line(f"poss {lo}-{min(hi, 100)}%", rs)

print("\n== SCORERS / ASSISTERS / PAIRS (from goal lists, can include odd entries) ==")
sc, asst, pairs = Counter(), Counter(), Counter()
for r in rows:
    for g in r["m"].get("UGo", []):
        sc[g["scorer"]] += 1
        if g.get("assister"):
            asst[g["assister"]] += 1
            pairs[(g["assister"], g["scorer"])] += 1
print("top scorers:   ", sc.most_common(6))
print("top assisters: ", asst.most_common(6))
print("top pairs (assister to scorer):", pairs.most_common(6))
print("man of the match:", Counter(r["motm"] for r in rows if r["motm"]).most_common(5))

print("\n== LAST 10 DAYS PLAYED ==")
by = defaultdict(list)
for r in rows:
    by[r["day"]].append(r)
for day in sorted(by)[-10:]:
    line(day, by[day])

with open("dll_matches_clean.csv", "w", newline="") as f:
    cols = ["date", "opp_id", "opp", "div", "home", "us", "them", "res", "min",
            "early", "poss", "shots", "sot", "opp_shots", "motm"]
    w = csv.writer(f)
    w.writerow(cols)
    for r in rows:
        w.writerow([r[c] for c in cols])
print("\nsaved dll_matches_clean.csv")