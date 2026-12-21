#!/usr/bin/env python3
"""Compute sunset and golden-hour times for 2027 at Bali spots.

Library: astral 3.2 (pinned in requirements.txt). Timezone: Asia/Makassar (WITA, UTC+8).
Definitions (astral defaults):
  golden_hour_start  sun 6 degrees above the horizon, going down
  sunset             upper limb touches the horizon (-0.833 degrees)
  golden_hour_end    sun 4 degrees below the horizon
  civil_dusk         sun 6 degrees below the horizon
Run:  python3 scripts/generate.py
"""
import csv, json, os, sys
from datetime import date, timedelta
from zoneinfo import ZoneInfo
from astral import LocationInfo, SunDirection
from astral.sun import sun, golden_hour

YEAR = 2027
TZ = ZoneInfo("Asia/Makassar")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# slug, name, area, lat, lon, note
SPOTS = [
    ("batu-belig", "Batu Belig", "Kerobokan", -8.6728, 115.1518, ""),
    ("canggu-batu-bolong", "Canggu (Batu Bolong)", "Canggu", -8.6595, 115.1300, ""),
    ("echo-beach", "Echo Beach", "Canggu", -8.6545, 115.1235, ""),
    ("pererenan", "Pererenan", "Pererenan", -8.6490, 115.1180, ""),
    ("seminyak", "Seminyak", "Seminyak", -8.6915, 115.1580, ""),
    ("double-six", "Double Six (Legian)", "Legian", -8.7036, 115.1610, ""),
    ("kuta", "Kuta", "Kuta", -8.7180, 115.1680, ""),
    ("jimbaran", "Jimbaran", "Jimbaran", -8.7900, 115.1630, ""),
    ("uluwatu", "Uluwatu", "Bukit", -8.8291, 115.0849, "Cliff top, the horizon is open and slightly lower than at sea level."),
    ("tanah-lot", "Tanah Lot", "Tabanan", -8.6212, 115.0868, ""),
    ("ubud-ridge", "Ubud ridge (Campuhan)", "Ubud", -8.5044, 115.2487,
     "Inland. The sun drops behind hills and rice terraces, not the sea. Times are for a flat horizon; real light fades earlier behind the ridge."),
    ("nusa-dua", "Nusa Dua", "Nusa Dua", -8.8000, 115.2330,
     "East-facing coast. The sun sets behind the island, so there is no ocean sunset here. Times are the astronomical sunset."),
]

def hm(dt):
    dt = dt.astimezone(TZ)
    dt = (dt + timedelta(seconds=30)).replace(second=0, microsecond=0)  # round to nearest minute
    return dt.strftime("%H:%M")

def main():
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
    all_rows = {}
    for slug, name, area, lat, lon, note in SPOTS:
        loc = LocationInfo(name, "Bali", "Asia/Makassar", lat, lon)
        rows = []
        d = date(YEAR, 1, 1)
        while d.year == YEAR:
            s = sun(loc.observer, date=d, tzinfo=TZ)
            gs, ge = golden_hour(loc.observer, date=d, direction=SunDirection.SETTING, tzinfo=TZ)
            rows.append({
                "date": d.isoformat(),
                "golden_hour_start": hm(gs),
                "sunset": hm(s["sunset"]),
                "golden_hour_end": hm(ge),
                "civil_dusk": hm(s["dusk"]),
                "minutes_golden_to_sunset": int(round((s["sunset"] - gs).total_seconds() / 60)),
            })
            d += timedelta(days=1)
        all_rows[slug] = rows
        with open(os.path.join(ROOT, "data", f"{slug}.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader(); w.writerows(rows)
        with open(os.path.join(ROOT, "data", f"{slug}.json"), "w") as f:
            json.dump({"spot": name, "slug": slug, "area": area, "lat": lat, "lon": lon,
                       "timezone": "Asia/Makassar (UTC+8)", "year": YEAR, "note": note, "days": rows}, f, indent=1)

    # combined monthly table
    def mins(t): return int(t[:2]) * 60 + int(t[3:])
    def fmt(m): return f"{m // 60:02d}:{m % 60:02d}"
    lines = ["spot,month,sunset_earliest,sunset_latest,sunset_average,golden_hour_start_average"]
    md = ["| Spot | " + " | ".join(date(2027, m, 1).strftime("%b") for m in range(1, 13)) + " |",
          "|---|" + "---|" * 12]
    for slug, name, *_ in SPOTS:
        cells = []
        for m in range(1, 13):
            r = [x for x in all_rows[slug] if int(x["date"][5:7]) == m]
            ss = [mins(x["sunset"]) for x in r]; gg = [mins(x["golden_hour_start"]) for x in r]
            lines.append(f"{name},{m:02d},{fmt(min(ss))},{fmt(max(ss))},{fmt(round(sum(ss)/len(ss)))},{fmt(round(sum(gg)/len(gg)))}")
            cells.append(fmt(round(sum(ss) / len(ss))))
        md.append(f"| {name} | " + " | ".join(cells) + " |")
    open(os.path.join(ROOT, "data", "monthly_summary.csv"), "w").write("\n".join(lines) + "\n")
    open(os.path.join(ROOT, "data", "monthly_average_sunset.md"), "w").write("\n".join(md) + "\n")

    # compact payload for the static page: {slug: {name, note, d: [[date? omitted] gs, ss, ge, dusk]}}
    page = {"year": YEAR, "spots": [
        {"slug": s[0], "name": s[1], "note": s[5],
         "days": [[r["golden_hour_start"], r["sunset"], r["golden_hour_end"], r["civil_dusk"]] for r in all_rows[s[0]]]}
        for s in SPOTS]}
    with open(os.path.join(ROOT, "docs", "data.json"), "w") as f:
        json.dump(page, f, separators=(",", ":"))
    print("ok", len(SPOTS), "spots")

if __name__ == "__main__":
    main()
