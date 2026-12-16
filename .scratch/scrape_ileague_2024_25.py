"""Scrape PERSIBO Bojonegoro's 2024-25 Liga 2 season from iLeague into
src/data/seasons/2024-25/.

iLeague only keeps one historical season with usable detail: PEGADAIAN_LIGA_2_2024-25.
The club page exposes 23 completed matches; each result page carries both starting
XIs, the bench, goal/card/substitution events, match statistics and the officiating
crew, which is deeper than what the site had for 2025-26.

Run:  python .scratch/scrape_ileague_2024_25.py [--force]
"""

import json
import re
import subprocess
import sys
import time
import urllib.parse
from datetime import datetime
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(r"C:/Pawon/sites/persibo")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
MONTHS = ["Januari", "Februari", "Maret", "April", "Mei", "Juni",
          "Juli", "Agustus", "September", "Oktober", "November", "Desember"]

SEASON = "2024-25"
COMP = "PEGADAIAN_LIGA_2_2024-25"
OUT = ROOT / "src/data/seasons" / SEASON
FORCE = "--force" in sys.argv[1:]
now = datetime.now().isoformat()


def get(url, data=None):
    last = None
    for attempt in range(4):
        cmd = ["curl", "-sS", "-L", "-m", "60", "-A", UA, url]
        if data:
            cmd += ["--data", data]
        try:
            out = subprocess.run(cmd, capture_output=True, text=True,
                                 encoding="utf-8", errors="replace", timeout=90)
            if out.returncode == 0 and out.stdout:
                time.sleep(0.4)
                return out.stdout
            last = RuntimeError(out.stderr or f"curl exit {out.returncode}")
        except Exception as exc:  # noqa: BLE001
            last = exc
        time.sleep(1.5 * (attempt + 1))
    raise last


def norm(name):
    return re.sub(r"[^A-Z0-9]", "", name.upper())


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def clean_venue(raw, url):
    """The venue runs straight into the club name in the page breadcrumb.

    Team names are read off the URL slug (.../<HOME_SLUG>/<AWAY_SLUG>) because the
    fixture list supplies the display names only after this page is parsed.
    """
    out = clean(raw)
    for slug in url.rstrip("/").split("/")[-2:]:
        team = slug.replace("_", " ").strip()
        idx = out.find(team)
        if idx > 0:
            out = out[:idx]
            break
    return out.strip(" ,")


# ---------------------------------------------------------------- standings
STAGES = {"Penyisihan": "Penyisihan", "PlayOff": "Play-off", "8 Besar": "8 Besar"}


def scrape_standings():
    """Full competition tables, tagged by stage and group.

    iLeague renders each table three times (desktop/tablet/mobile variants) under
    identical tab ids, so walking <table> order invents groups that do not exist.
    The tab list is the source of truth: one tab per group, and the tab label is
    the group letter. Deduplicate by club, since the repeated copies carry the
    same rows.
    """
    html = get(f"https://www.ileague.id/table/index/{COMP}")
    soup = BeautifulSoup(html, "html.parser")

    rows = []
    seen = set()
    # Tab ids are internal (X/Y, H-K, 1-3) and differ per stage; letter them A, B,
    # C... in the order they appear so the page reads like a real competition.
    group_letters = {}

    def num(v):
        v = v.replace("+", "").strip()
        try:
            return int(v)
        except ValueError:
            return 0

    for pane in soup.find_all("div", class_="info-ranking"):
        table = pane.find("table")
        if not table:
            continue
        trs = table.find_all("tr")
        if len(trs) < 2:
            continue
        header = [clean(c.get_text(" ", strip=True)) for c in trs[0].find_all(["td", "th"])]
        if "Poin" not in header:
            continue

        stage = "Penyisihan"
        for el in pane.find_all_previous(["h1", "h2", "h3", "h4", "h5", "strong", "p"], limit=8):
            txt = clean(el.get_text(" ", strip=True))
            match = next((label for key, label in STAGES.items() if key in txt and "Klasemen" in txt), None)
            if match:
                stage = match
                break

        if stage not in group_letters:
            group_letters[stage] = []
        pane_id = clean(pane.get("id", "")) or "?"
        if pane_id not in group_letters[stage]:
            group_letters[stage].append(pane_id)
        group = chr(64 + group_letters[stage].index(pane_id) + 1)

        for tr in trs[1:]:
            cells = [clean(c.get_text(" ", strip=True)) for c in tr.find_all("td")]
            if len(cells) < 10:
                continue
            club = cells[1]
            sig = (stage, club)
            if sig in seen:
                continue
            seen.add(sig)

            rows.append({
                "group": group,
                "stage": stage,
                "league": COMP,
                "scraped_at": now,
                "position": num(cells[0]),
                "klub_url": "",
                "club": club,
                "played": num(cells[2]),
                "won": num(cells[3]),
                "drawn": num(cells[4]),
                "lost": num(cells[5]),
                "goals_for": num(cells[6]),
                "goals_against": num(cells[7]),
                "goal_diff": num(cells[8]),
                "points": num(cells[9]),
                "form": clean(cells[10]) if len(cells) > 10 else "",
                "selanjutnya_url": "",
                "next_match": "",
            })

    return rows


def scrape_fixtures():
    html = get(f"https://www.ileague.id/clubs/single/{COMP}/PERSIBO_Bojonegoro")
    soup = BeautifulSoup(html, "html.parser")

    rows = []
    for a in soup.select("a.table-row"):
        href = a.get("href", "")
        m = re.search(r"/(\d{4}-\d{2}-\d{2})/", href)
        if not m:
            continue
        iso = m.group(1)
        y, mo, da = map(int, iso.split("-"))
        parts = [clean(x) for x in a.stripped_strings if clean(x)]
        if len(parts) < 4:
            continue
        home, second, third = parts[0], parts[1], parts[2]
        if second == "FT":
            status, score, away, venue, kickoff = "COMPLETED", third, parts[3], parts[-1], ""
        else:
            status, score, away, venue, kickoff = "SCHEDULED", "", third, parts[-1], second

        rows.append({
            "date": f"{da} {MONTHS[mo - 1]} {y}",
            "home_team": home,
            "away_team": away,
            "score": score,
            "status": status,
            "venue": venue,
            "match_url": href,
            "team": "PERSIBO Bojonegoro",
            "time": kickoff,
            "kickoff_iso": f"{iso}T{kickoff}:00+07:00" if status == "SCHEDULED" and kickoff else "",
            "scraped_at": now,
        })

    rows.sort(key=lambda r: r["match_url"])
    return rows


# -------------------------------------------------------------- match detail
POS_GROUPS = {"Penjaga Gawang", "Belakang", "Gelandang", "Penyerang", "Pemain Pengganti"}


def parse_lineup_table(table):
    """One team's lineup table.

    Each row is a single <td>: a position heading (<h4>), or a player link
    carrying minute markers as <i> icons plus the shirt number in a badge span.
    """
    starting, subs, coach = [], [], ""
    bucket = starting
    position = None

    for tr in table.find_all("tr"):
        heading = tr.find("h4")
        if heading:
            label = clean(heading.get_text(" ", strip=True))
            if label in POS_GROUPS:
                position = label if label != "Pemain Pengganti" else None
                bucket = subs if label == "Pemain Pengganti" else starting
            continue

        link = tr.find("a", class_="btn")
        if not link:
            continue

        # The player's name lives in the <a>'s own text nodes; the <span> holds
        # the shirt number and any minute markers sit in <i> siblings.
        name = clean(" ".join(t for t in link.find_all(string=True, recursive=False)))
        if not name:
            name = clean(re.sub(r"'?\d+'?", "", link.get_text(" ", strip=True)))
        if not name or name in POS_GROUPS:
            continue

        minutes = [int(m) for m in re.findall(r"'(\d+)", link.get_text(" ", strip=True))]
        # The shirt number sits in a badge span beside the link, not inside it.
        badge = tr.find("span", class_=lambda c: c and "btn-primary" in c)
        number = clean(badge.get_text(" ", strip=True)) if badge else ""

        cards = []
        for i in link.find_all("i"):
            style = (i.get("style") or "").lower()
            if "yellow" in style:
                cards.append("yellow")
            elif "red" in style:
                cards.append("red")

        player = {
            "name": name,
            "jersey_number": int(number) if number.isdigit() else 0,
            "position": position if bucket is starting else None,
        }
        if minutes:
            player["substitution_minutes"] = minutes
        if cards:
            player["cards"] = cards
        bucket.append(player)

    return {"starting_xi": starting, "substitutes": subs, "coach": coach}


def scrape_detail(url):
    html = get(url)
    soup = BeautifulSoup(html, "html.parser")

    tables = soup.find_all("table")
    home_lineup = parse_lineup_table(tables[1]) if len(tables) > 1 else {"starting_xi": [], "substitutes": [], "coach": ""}
    away_lineup = parse_lineup_table(tables[2]) if len(tables) > 2 else {"starting_xi": [], "substitutes": [], "coach": ""}

    # events: goal / card / substitution cards carry title + data-content
    events = []
    kind_map = {"Gol": "goal", "Kartu Kuning": "yellow_card", "Kartu Merah": "red_card",
                "Pergantian Pemain": "substitution", "Pergantian pemain": "substitution"}
    for el in soup.select(".card-result"):
        title = el.get("title", "")
        content = clean(el.get("data-content", ""))
        minute = clean(el.get_text(" ", strip=True))
        etype = next((v for k, v in kind_map.items() if title.startswith(k)), None)
        if not etype:
            continue
        team = clean(re.sub(r"^(Gol|Kartu Kuning|Kartu Merah|Pergantian [Pp]emain)\s*", "", title))
        number = ""
        mnum = re.match(r"^(\d+)\.\s*(.*)$", content)
        if mnum:
            number, content = mnum.group(1), mnum.group(2)
        events.append({
            "type": etype,
            "minute": minute,
            "player": content,
            "jersey_number": int(number) if number.isdigit() else None,
            "team": team,
        })

    # officials
    officials = {"referee": "", "assistant_referee_1": "", "assistant_referee_2": "",
                 "fourth_official": "", "match_commissioner": ""}
    txt = clean(soup.get_text(" ", strip=True))
    for label, key in (("Pengawas Pertandingan", "match_commissioner"),
                       ("Wasit", "referee"),
                       ("Asisten Wasit 1", "assistant_referee_1"),
                       ("Asisten Wasit 2", "assistant_referee_2"),
                       ("Wasit Cadangan", "fourth_official")):
        m = re.search(rf"{label}\s+([A-Z][A-Z .'\-]{{3,40}}?)(?=\s+(?:Pengawas|Wasit|Asisten|Histori|$))", txt)
        if m:
            officials[key] = clean(m.group(1))

    # statistics: <li><span.left>home</span><span.center>label</span><span.right>away</span>
    STAT_KEYS = {
        "Penguasaan bola %": "possession",
        "Tembakan ke gawang": "shots_on_target",
        "Total tembakan": "shots",
        "Akurasi tembakan %": "shot_accuracy",
        "Umpan sukses": "passes_completed",
        "Umpan gagal": "passes_failed",
        "Tendangan sudut": "corners",
        "Tekel sukses": "tackles_won",
        "Offside": "offsides",
        "Pelanggaran": "fouls",
        "Kartu Kuning": "yellow_cards",
        "Kartu Merah": "red_cards",
    }
    stats = {}
    for li in soup.select("ul li"):
        centre = li.find("span", class_="center")
        left = li.find("span", class_="left")
        right = li.find("span", class_="right")
        if not (centre and left and right):
            continue
        key = STAT_KEYS.get(clean(centre.get_text(" ", strip=True)))
        if not key:
            continue

        def val(span):
            raw = clean(span.get_text(" ", strip=True))
            try:
                return float(raw) if "." in raw else int(raw)
            except ValueError:
                return None

        stats[key] = {"home": val(left), "away": val(right)}

    # header data
    score_el = soup.select_one(".score, .match-score, h2")
    date_m = re.search(r"(\d{1,2})\s+(Januari|Februari|Maret|April|Mei|Juni|Juli|Agustus|September|Oktober|November|Desember)\s+(\d{4})", txt)
    venue_m = re.search(r"(\d{4}),\s*([A-Z][A-Za-z .'\-]{3,40})", txt)

    # coaches: one row with two columns, each "Pelatih<br><h4>NAME</h4>"
    coaches = []
    for h4 in soup.find_all("h4"):
        block = h4.find_parent("div", class_="col-lg-5")
        if not block:
            continue
        if "Pelatih" not in clean(block.get_text(" ", strip=True)):
            continue
        coaches.append(clean(h4.get_text(" ", strip=True)))
    if len(coaches) >= 2:
        home_lineup["coach"], away_lineup["coach"] = coaches[0], coaches[1]
    elif len(coaches) == 1:
        home_lineup["coach"] = coaches[0]

    return {
        "match_url": url,
        "scraped_at": now,
        "date": date_m.group(0) if date_m else "",
        "venue": clean_venue(venue_m.group(2), url) if venue_m else "",
        "lineups": {"home_team": home_lineup, "away_team": away_lineup},
        "events": events,
        "statistics": stats,
        "officials": officials,
        "base_team": "PERSIBO Bojonegoro",
    }


# ---------------------------------------------------------------------- main
def guard():
    if OUT.exists() and (OUT / "standings.json").exists() and not FORCE:
        sys.exit(f"refusing to overwrite {OUT.relative_to(ROOT)}; re-run with --force")


def main():
    guard()
    OUT.mkdir(parents=True, exist_ok=True)

    print("standings...")
    standings = scrape_standings()
    print("  rows:", len(standings))

    print("fixtures...")
    fixtures = scrape_fixtures()
    print("  fixtures:", len(fixtures), "completed:", sum(1 for f in fixtures if f["status"] == "COMPLETED"))

    # teams + logos from the fixtures page
    html = get(f"https://www.ileague.id/clubs/single/{COMP}/PERSIBO_Bojonegoro")
    logos = dict((n, u) for u, n in re.findall(
        r'src="([^"]*uploads/images/logo[^"]*)"[^>]*alt="logo-([^"]+)"', html))
    teams = {}
    for row in standings:
        name = row["club"]
        key = norm(name)
        if key not in teams:
            teams[key] = {"name": name, "url": None,
                          "logo_url": logos.get(name, ""), "ileague_url": "", "scraped_at": now}

    print("details...")
    details = []
    for i, fx in enumerate(fixtures, 1):
        if not fx["match_url"]:
            continue
        try:
            d = scrape_detail(fx["match_url"])
            d["home_team"] = fx["home_team"]
            d["away_team"] = fx["away_team"]
            d["score"] = fx["score"]
            hs, _, as_ = fx["score"].partition(":")
            d["home_score"] = int(hs) if hs.isdigit() else 0
            d["away_score"] = int(as_) if as_.isdigit() else 0
            details.append(d)
            print(f"  [{i}/{len(fixtures)}] {fx['home_team']} {fx['score']} {fx['away_team']}"
                  f" (xi {len(d['lineups']['home_team']['starting_xi'])}"
                  f"/{len(d['lineups']['away_team']['starting_xi'])},"
                  f" events {len(d['events'])})")
        except Exception as exc:  # noqa: BLE001
            print(f"  [{i}/{len(fixtures)}] FAILED {fx['match_url']}: {exc}")

    json.dump(standings, open(OUT / "standings.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump(list(teams.values()), open(OUT / "teams.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump(fixtures, open(OUT / "fixtures.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump(details, open(OUT / "matchDetails.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
