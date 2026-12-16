import json, re, subprocess, sys, time, urllib.parse
from datetime import datetime
from bs4 import BeautifulSoup
from pathlib import Path

ROOT = Path(r"C:/Pawon/sites/persibo")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
MONTHS = ["Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]
# The live season. Everything else under src/data/seasons/ is a frozen archive.
ACTIVE_SEASON = "2026-27"
SEASONS = [ACTIVE_SEASON]

# Seasons whose files already exist on disk are treated as archives: scraping them
# would overwrite published history, which is not recoverable once committed over.
# Pass --force to scrape one anyway (e.g. a genuine data correction).
FORCE = "--force" in sys.argv[1:]

def guard(season):
    out = ROOT/"src/data/seasons"/season
    if season == ACTIVE_SEASON or FORCE:
        return
    if (out/"standings.json").exists():
        sys.exit(
            f"refusing to overwrite frozen archive {season} "
            f"({out.relative_to(ROOT)}). Re-run with --force if this is intentional."
        )
now = datetime.now().isoformat()

def get(url, data=None):
    last = None
    for attempt in range(4):
        cmd = ["curl", "-sS", "-L", "-A", UA, url]
        if data:
            cmd += ["--data", data.decode()]
        try:
            out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
            if out.returncode == 0 and out.stdout:
                time.sleep(0.5)
                return out.stdout
            last = RuntimeError(out.stderr or f"curl exit {out.returncode}")
        except Exception as e:
            last = e
        time.sleep(2.0 * (attempt + 1))
    raise last

def norm(name):
    return re.sub(r"[^A-Z0-9]", "", name.upper())

# Preserve display names already used by the site.
old_names = {}
for f in [ROOT/"src/data/teams.json", ROOT/"src/data/standings.json", ROOT/f"src/data/seasons/{ACTIVE_SEASON}/standings.json", ROOT/f"src/data/seasons/{ACTIVE_SEASON}/teams.json"]:
    if f.exists():
        for row in json.load(open(f, encoding="utf-8")):
            n = row.get("name") or row.get("club")
            if n: old_names[norm(n)] = n

ALIASES = {
    "PERSEKAT": "Persekat Tegal",
    "PESIKKUNINGAN": "Pesik",
    "PPERSIKAKARANGANYAR": "PERSIKA Karanganyar",
    "PERSIBANGGAPURBALINGGA": "Persibangga",
    "PERSIPANIPANIAI": "Persipani",
    "PERSIKUTIMPATRIOTUNITED": "PERSIKUTIM United",
    "PSNGADA": "Psn Ngada",
}

def display_name(name):
    known = old_names.get(norm(name)) or ALIASES.get(norm(name))
    if known: return known
    keep = {"FC","PSDS","PSGC","RANS","PERSIBO","BFC"}
    return " ".join(p if p in keep else p.capitalize() for p in name.split())

def group_numbers(season):
    d = get(f"https://www.ileague.id/embed/klasemen/xlarge/basic/liga_nusantara_{season.lower()}")
    soup = BeautifulSoup(d, "html.parser")
    vals = [int(b.get("value")) for b in soup.select("form button[name=wilayah]") if b.get("value")]
    fallback = [1,2,3,4] if season == "2025-26" else [1,2,3]
    return sorted(set(vals)) or fallback

def scrape_standings(season):
    # /embed/gotowilayah selalu membalas Grup A walau wilayah diganti (dicek
    # 25 November 2026), jadi satu sumber: /table/index memuat semua grup
    # lengkap dengan gol, selisih, form, dan poin.
    rows = []
    d = get(f"https://www.ileague.id/table/index/LIGA_NUSANTARA_{season}")
    soup = BeautifulSoup(d, "html.parser")
    for gi, table in enumerate(soup.find_all("table")):
        for tr in table.find_all("tr")[1:]:
            cells = tr.find_all("td")
            if len(cells) < 10: continue
            a = cells[1].find("a")
            club_raw = re.sub(r"\s+", " ", (a.get_text(" ", strip=True) if a else cells[1].get_text(" ", strip=True)))
            # Live table marks some clubs with a trailing * (qualification/points note).
            club_raw = re.sub(r"\s*\*+$", "", club_raw)
            img = a.find("img") if a else cells[1].find("img")
            club_url = a.get("href") if a else ""
            logo = img.get("src") if img else ""
            def num(cell):
                v = cell.get_text(strip=True).replace("\u2212", "-").replace("\u2013", "-")
                return int(re.sub(r"[^0-9-]", "", v) or 0)
            rows.append({
                "group": chr(65+gi), "league": f"LIGA_NUSANTARA_{season}",
                "scraped_at": now, "position": num(cells[0]), "klub_url": (club_url or "").lower(),
                "club": display_name(club_raw), "played": num(cells[2]), "won": num(cells[3]),
                "drawn": num(cells[4]), "lost": num(cells[5]), "goals_for": num(cells[6]),
                "goals_against": num(cells[7]), "goal_diff": num(cells[8]), "points": num(cells[9]),
                "form": cells[10].get_text(" ", strip=True) if len(cells) > 10 else "",
                "selanjutnya_url": "", "next_match": "",
                "_logo": logo, "_raw": club_raw,
            })
    deduped = rows
    # The embed renders some groups twice (desktop/mobile); keep first row per club.
    seen = set()
    deduped = []
    for r in rows:
        key = (r["group"], norm(r["club"]))
        if key in seen:
            continue
        seen.add(key)
        deduped.append(r)
    # next_match: tanggal laga berikut tiap klub, dari fixtures yang barusan discrape.
    # Hanya fixtures PERSIBO yang discrape, jadi klub lain mungkin tetap kosong.
    next_by_club = {}
    for fx in fixtures:
        if fx["status"] != "SCHEDULED":
            continue
        m_iso = re.search(r"(\d{4}-\d{2}-\d{2})", fx.get("match_url", ""))
        key_iso = m_iso.group(1) if m_iso else ""
        for side in (fx["home_team"], fx["away_team"]):
            k = norm(side)
            if k not in next_by_club or (key_iso and key_iso < next_by_club[k][0]):
                next_by_club[k] = (key_iso, fx["date"])
    for r in deduped:
        nx = next_by_club.get(norm(r["club"]))
        if nx and nx[1]:
            r["next_match"] = nx[1]

    counters = {}
    for r in deduped:
        counters[r["group"]] = counters.get(r["group"], 0) + 1
        r["position"] = counters[r["group"]]
    return deduped

def full_table_stats(season):
    d = get(f"https://www.ileague.id/table/index/LIGA_NUSANTARA_{season}")
    soup = BeautifulSoup(d, "html.parser")
    out = {}
    seen = set()
    for table in soup.find_all("table"):
        trs = table.find_all("tr")
        if len(trs) < 2: continue
        sig = tuple(re.sub(r"\s+", " ", tr.find_all(["td","th"])[1].get_text(" ", strip=True)).upper() for tr in trs[1:] if len(tr.find_all(["td","th"])) > 1)
        if not sig or sig in seen: continue
        seen.add(sig)
        for tr in trs[1:]:
            cells = tr.find_all("td")
            if len(cells) < 10: continue
            name = re.sub(r"\s+", " ", cells[1].get_text(" ", strip=True))
            def num(v):
                # Sumber pakai minus unicode (U+2212) / en dash; int() murni akan ValueError.
                return int(re.sub(r"[^0-9-]", "", v.replace("\u2212", "-").replace("\u2013", "-")) or 0)
            try:
                out[norm(name)] = {
                    "goals_for": num(cells[6].get_text(strip=True)),
                    "goals_against": num(cells[7].get_text(strip=True)),
                    "goal_diff": num(cells[8].get_text(strip=True)),
                    "form": cells[10].get_text(" ", strip=True),
                }
            except ValueError:
                pass
    return out

def scrape_fixtures(season):
    d = get(f"https://www.ileague.id/clubs/single/LIGA_NUSANTARA_{season}/PERSIBO_Bojonegoro")
    soup = BeautifulSoup(d, "html.parser")
    fx = soup.find(id="fixtures")
    rows = []
    for a in fx.select("a.table-row") if fx else []:
        href = a.get("href", "")
        m = re.search(r"/(\d{4}-\d{2}-\d{2})/", href)
        if not m: continue
        iso = m.group(1)
        y, mo, da = map(int, iso.split("-"))
        parts = [x.strip() for x in a.stripped_strings]
        if len(parts) < 4: continue
        home, second, third = parts[0], parts[1], parts[2]
        if second == "FT":
            status, score, away, venue, time = "COMPLETED", third, parts[3], parts[-1], ""
        else:
            status, score, away, venue, time = "SCHEDULED", "", third, parts[-1], second
        if season == "2025-26" and status != "COMPLETED":
            continue
        rows.append({
            "date": f"{da} {MONTHS[mo-1]} {y}",
            "home_team": home, "away_team": away, "score": score, "status": status,
            "venue": venue, "match_url": href, "team": "PERSIBO Bojonegoro",
            "time": time,
            "kickoff_iso": f"{iso}T{time}:00+07:00" if status == "SCHEDULED" else "",
            "scraped_at": now,
        })
    rows.sort(key=lambda r: r["match_url"])
    return rows

for season in SEASONS:
    guard(season)
    print("scraping", season)
    fixtures = scrape_fixtures(season)
    standings = scrape_standings(season)
    stats = full_table_stats(season)
    teams = {}
    for r in standings:
        st = stats.get(norm(r["_raw"]))
        if st:
            r.update({k: st[k] for k in ("goals_for","goals_against","goal_diff","form")})
        tkey = norm(r["club"])
        if tkey not in teams and r["_logo"]:
            teams[tkey] = {
                "name": r["club"], "url": None, "logo_url": r["_logo"],
                "ileague_url": r["klub_url"], "scraped_at": now,
            }
    for r in standings:
        r.pop("_logo", None); r.pop("_raw", None)
    out = ROOT/"src/data/seasons"/season
    out.mkdir(parents=True, exist_ok=True)
    # A finished match loses its kick-off time in the scrape ("FT" replaces it).
    # Keep the time already on disk so result pages do not go blank.
    prev_path = out/"fixtures.json"
    prev = {}
    if prev_path.exists():
        for row in json.load(open(prev_path, encoding="utf-8")):
            prev[(row["date"], norm(row["home_team"]), norm(row["away_team"]))] = row
    for row in fixtures:
        old = prev.get((row["date"], norm(row["home_team"]), norm(row["away_team"])))
        if old:
            row["time"] = row["time"] or old.get("time", "")
            row["kickoff_iso"] = row["kickoff_iso"] or old.get("kickoff_iso", "")
    json.dump(standings, open(out/"standings.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump(list(teams.values()), open(out/"teams.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump(fixtures, open(out/"fixtures.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
    print("  standings", len(standings), "teams", len(teams), "fixtures", len(fixtures))
    print("  persibo:", [(r["group"], r["position"], r["played"], r["points"], r["goal_diff"]) for r in standings if "PERSIBO" in r["club"].upper()])
    comp = [f for f in fixtures if f["status"]=="COMPLETED"]
    print("  completed", len(comp), "scheduled", len(fixtures)-len(comp))

# match details: seed the frozen archive once; never overwrite existing season data.
old_md = ROOT/"src/data/matchDetails.json"
out25 = ROOT/"src/data/seasons/2025-26/matchDetails.json"
out26 = ROOT/"src/data/seasons/2026-27/matchDetails.json"
if not out25.exists() and old_md.exists():
    json.dump(json.load(open(old_md, encoding="utf-8")), open(out25,"w",encoding="utf-8"), ensure_ascii=False, indent=2)
    print("archive match details seeded", out25)
if not out26.exists():
    json.dump([], open(out26,"w",encoding="utf-8"))
    print("current match details initialised", out26)
