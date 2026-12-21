# Bali sunset times 2027

Daily sunset and golden-hour times for 2027 at 12 spots in Bali, as CSV, JSON and a small web page where you pick a date and a spot.

Made for people planning an evening, and by the team at [IZZI Rooftop](https://izzibali.com), a rooftop restaurant and shisha lounge in Batu Belig.

**Try it:** open [`docs/index.html`](docs/index.html) (or the GitHub Pages version once the repo is published: Settings, Pages, branch `main`, folder `/docs`).

## What is in here

| Path | What |
|---|---|
| `data/<spot>.csv`, `data/<spot>.json` | One file per spot, 365 days |
| `data/monthly_summary.csv` | Earliest, latest and average sunset per spot and month |
| `data/monthly_average_sunset.md` | The same, as a table (below) |
| `docs/` | Static page, no build step, no tracking |
| `scripts/generate.py` | Computes everything |

Columns: `date`, `golden_hour_start`, `sunset`, `golden_hour_end`, `civil_dusk`, `minutes_golden_to_sunset`. All times are local, WITA (UTC+8), rounded to the minute.

Definitions, from the [astral](https://github.com/sffjunkie/astral) library:

- golden hour starts when the sun is 6 degrees above the horizon and ends when it is 4 degrees below
- sunset is the moment the top edge of the sun meets a flat sea-level horizon
- civil dusk is the sun 6 degrees below the horizon

## Spots

Batu Belig, Canggu (Batu Bolong), Echo Beach, Pererenan, Seminyak, Double Six, Kuta, Jimbaran, Uluwatu, Tanah Lot, Ubud ridge (Campuhan), Nusa Dua.

Two are special:

- **Ubud ridge** is inland. The sun goes behind hills and rice terraces, so the light fades before the listed minute. Treat the time as the latest possible.
- **Nusa Dua** faces east. The sun sets behind the island, so there is no ocean sunset. The time is still the astronomical sunset.

Spots along the west coast are within about 1 minute of each other, because Bali is small. Where you stand matters more than the longitude.

## Average sunset by month

Monthly averages run from 18:07 in May to 18:45 in January.

| Spot | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Batu Belig | 18:45 | 18:44 | 18:32 | 18:17 | 18:07 | 18:09 | 18:15 | 18:18 | 18:16 | 18:14 | 18:20 | 18:33 |
| Canggu (Batu Bolong) | 18:45 | 18:44 | 18:32 | 18:17 | 18:08 | 18:09 | 18:15 | 18:18 | 18:16 | 18:14 | 18:20 | 18:33 |
| Echo Beach | 18:45 | 18:44 | 18:32 | 18:17 | 18:08 | 18:09 | 18:15 | 18:18 | 18:16 | 18:14 | 18:20 | 18:33 |
| Pererenan | 18:45 | 18:44 | 18:32 | 18:17 | 18:08 | 18:09 | 18:15 | 18:18 | 18:16 | 18:14 | 18:20 | 18:33 |
| Seminyak | 18:45 | 18:44 | 18:32 | 18:17 | 18:07 | 18:09 | 18:15 | 18:18 | 18:16 | 18:14 | 18:20 | 18:33 |
| Double Six (Legian) | 18:45 | 18:44 | 18:32 | 18:17 | 18:07 | 18:08 | 18:15 | 18:18 | 18:16 | 18:14 | 18:20 | 18:33 |
| Kuta | 18:45 | 18:44 | 18:32 | 18:17 | 18:07 | 18:08 | 18:15 | 18:18 | 18:16 | 18:14 | 18:20 | 18:33 |
| Jimbaran | 18:45 | 18:44 | 18:32 | 18:17 | 18:07 | 18:08 | 18:15 | 18:18 | 18:16 | 18:14 | 18:20 | 18:34 |
| Uluwatu | 18:46 | 18:45 | 18:33 | 18:17 | 18:08 | 18:09 | 18:15 | 18:18 | 18:16 | 18:14 | 18:20 | 18:34 |
| Tanah Lot | 18:45 | 18:45 | 18:33 | 18:17 | 18:08 | 18:09 | 18:15 | 18:19 | 18:16 | 18:14 | 18:20 | 18:34 |
| Ubud ridge (Campuhan) | 18:45 | 18:44 | 18:32 | 18:16 | 18:07 | 18:08 | 18:15 | 18:18 | 18:16 | 18:13 | 18:19 | 18:33 |
| Nusa Dua | 18:45 | 18:44 | 18:32 | 18:16 | 18:07 | 18:08 | 18:14 | 18:18 | 18:16 | 18:14 | 18:19 | 18:33 |

At Batu Belig the earliest sunset of 2027 is 18:06 on 22 May and the latest is 18:47 on 6 February.

## Run it yourself

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python3 scripts/generate.py
```

Change `YEAR` or the `SPOTS` list in `scripts/generate.py` to add your own place.

## Checked against

Spot checks for Batu Belig against [sunrise-sunset.org](https://sunrise-sunset.org/api) and, for Denpasar, [timeanddate.com](https://www.timeanddate.com/sun/indonesia/denpasar?month=6&year=2027):

| Date | This repo | Reference | Difference |
|---|---|---|---|
| 2027-03-21 | 18:30 | 18:30 (sunrise-sunset.org) | 0 min |
| 2027-06-21 | 18:09 | 18:09 (timeanddate, Denpasar), 18:10 (sunrise-sunset.org) | up to 1 min |
| 2027-12-21 | 18:36 | 18:36 (sunrise-sunset.org) | 0 min |

Golden hour has no single standard. Photographers use anything from 4 to 6 degrees, so expect other sites to give a slightly different start.

## Best months

For clear skies, June to September is the safer bet. It is the dry season: less cloud on the horizon, and sunset comes a little before 18:20. April, May and October are decent shoulder months.

November to March is the rainy season. Sunsets are later (18:30 to 18:45), but afternoon cloud and storms often block the horizon. You can still get a good one, they just come with a lower hit rate. This is general climatology, not something the script computes. Check the forecast the same day.

## Where to watch

Short, honest tips. Check the venue's own hours and policies before you go.

- **Batu Belig:** a quiet stretch with a black-sand beach and few crowds. For height and a roof over your head, [IZZI Rooftop](https://izzibali.com) has a terrace facing the ocean sunset and an air-conditioned room with the same view if it rains. Open daily 2 PM to 4 AM.
- **Canggu, Batu Bolong:** busy and lively, parking is hard. Come 45 minutes early.
- **Echo Beach:** more space on the sand, a mix of surfers and cafes. Currents are strong, so stay out of the water at dusk.
- **Pererenan:** calmer than Canggu, rocky at low tide. Good for a walk.
- **Seminyak and Double Six:** wide beach and plenty of beach clubs, so you can sit with a drink or on the sand.
- **Kuta:** big crowds and surf lessons, an easy sunset with no booking.
- **Jimbaran:** the seafood tables on the sand. Come before 17:30 if you want a table by the water.
- **Uluwatu:** cliff-top views over open water. The roads are slow in the late afternoon, so allow extra time.
- **Tanah Lot:** the temple at sunset is the postcard shot, and also the most crowded. Arrive early, tickets are sold at the gate.
- **Ubud ridge:** a walk along the Campuhan ridge at the end of the day, golden grass, no sea.
- **Nusa Dua:** no ocean sunset, since the coast faces east. Come for sunrise instead.

## Licence

Code: MIT. Data: CC BY 4.0, see [`LICENSE`](LICENSE) and [`LICENSE-DATA.md`](LICENSE-DATA.md).

---

Made by IZZI Rooftop, Bali &rarr; [izzibali.com](https://izzibali.com)
