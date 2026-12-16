"""Fill 2026-27 squad profiles from iLeague singleplayer pages.

players.json now holds the 2026-27 squad (basic info). This scrapes the position,
full name, age, country and club history for members who don't yet have a profile
in playerDetails.json, matched by short name and then by full name, so a returning
player whose short name changed (RIO VALENTINO was "RIO" in 2025-26) is not
duplicated. Returning players are left untouched.

Statistics stay 0: the 2026-27 season has not started, and derive-player-stats only
runs over 2024-25 / 2025-26 match details.

Run: python .scratch/scrape_ileague_2026_27_details.py
"""

import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path

import requests
from bs4 import BeautifulSoup

ROOT = Path(r"C:/Pawon/sites/persibo")
PLAYERS = ROOT / "src/data/players.json"
DETAILS = ROOT / "src/data/playerDetails.json"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"


def norm(name):
    return re.sub(r"[^A-Z0-9]", "", (name or "").upper())


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def get(url):
    last = None
    for attempt in range(4):
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=60)
            if r.status_code == 200 and r.text:
                return r.text
            last = RuntimeError(f"HTTP {r.status_code}")
        except Exception as exc:  # noqa: BLE001
            last = exc
        time.sleep(1.5 * (attempt + 1))
    raise last


def profile_fields(soup):
    """Klub / Posisi / Usia / Negara sit in a two-column label-value table; the
    full name is the bold colspan=2 cell that is not the crest link."""
    table = soup.select_one(".single-player .info-player table") or soup
    fields = {"full_name": "", "club": "", "position": "", "age": "", "country": ""}
    for td in table.select('td[colspan="2"]'):
        if td.find("a"):
            continue
        text = clean(td.get_text(" ", strip=True))
        if text:
            fields["full_name"] = text
            break
    label_map = {"Klub": "club", "Posisi": "position", "Usia": "age", "Negara": "country"}
    for tr in table.find_all("tr"):
        cells = [clean(c.get_text(" ", strip=True)) for c in tr.find_all("td")]
        if len(cells) >= 2 and cells[0] in label_map:
            fields[label_map[cells[0]]] = cells[1]
    return fields


def history_rows(soup):
    """Career table: Kompetisi | Tahun | Klub | Penampilan | Gol | Penyelamatan | Kartu."""
    rows = []
    for table in soup.find_all("table"):
        first = table.find("tr")
        if not first:
            continue
        head = [clean(c.get_text(" ", strip=True)).upper() for c in first.find_all(["td", "th"])]
        if not any("KOMPETISI" in h for h in head):
            continue
        for tr in table.find_all("tr"):
            cells = [clean(c.get_text(" ", strip=True)) for c in tr.find_all("td")]
            if len(cells) < 7 or cells[0].lower() == "kompetisi":
                continue
            rows.append({
                "competition": cells[0],
                "year": cells[1],
                "klub_url": "https://www.ileague.id",
                "club": cells[2],
                "appearances": cells[3],
                "goals": cells[4],
                "saves": cells[5],
                "cards": cells[6] if cells[6] else "/",
            })
        break
    return rows


# iLeague blanked the Posisi field for 2026-27, but older competition pages for
# the same player still carry it, so fill the gaps from there.
COMP_SLUG = {
    "LIGA NUSANTARA 2026-27": "liga_nusantara_2026-27",
    "PEGADAIAN CHAMPIONSHIP 2025-26": "pegadaian_championship_2025-26",
    "EPA SUPER LEAGUE U20 2025-2026": "epa_super_league_u20_2025-2026",
    "EPA LIGA 1 U20 2024-25": "epa_liga_1_u20_2024-25",
    "BRI LIGA 1 2024-25": "bri_liga_1_2024-25",
    "EPA LIGA 1 U18 2024-25": "epa_liga_1_u18_2024-25",
    "EPA LIGA 1 U16 2024-25": "epa_liga_1_u16_2024-25",
    "PNM LIGA NUSANTARA 2024-25": "pnm_liga_nusantara_2024-25",
    "PEGADAIAN LIGA 2 2023-24": "pegadaian_liga_2_2023-24",
    "EPA LIGA 1 U16 2023-24": "epa_liga_1_u16_2023-24",
}
PAST_PATHS = ["liga_nusantara_2025-26", "pegadaian_liga_2_2024-25"]


def backfill_positions(details, players):
    by_name = {p["name"]: p for p in details}
    filled = 0
    for player in players:
        det = by_name.get(player["name"])
        if not det or det.get("position") or not det.get("detail_url"):
            continue
        slug = re.search(r"/singleplayer/[^/]+/([^?]+)", det["detail_url"])
        if not slug:
            continue
        paths = PAST_PATHS + [
            COMP_SLUG[row["competition"]]
            for row in det.get("club_history", [])
            if row.get("competition") in COMP_SLUG
        ]
        for path in dict.fromkeys(paths):
            try:
                fields = profile_fields(BeautifulSoup(
                    get(f"https://www.ileague.id/clubs/singleplayer/{path}/{slug.group(1)}"),
                    "html.parser",
                ))
            except Exception:  # noqa: BLE001
                continue
            if fields["position"]:
                det["position"] = fields["position"]
                filled += 1
                print(f"  posisi {player['name']}: {fields['position']} ({path})")
                break
    return filled


def main():
    now = datetime.now().astimezone().isoformat()
    players = json.loads(PLAYERS.read_text(encoding="utf-8"))
    details = json.loads(DETAILS.read_text(encoding="utf-8"))

    known = set()
    for p in details:
        known.add(norm(p["name"]))
        if p.get("full_name"):
            known.add(norm(p["full_name"]))

    added, skipped, failed = [], [], []
    for i, player in enumerate(players, 1):
        short = player["name"]
        url = player.get("detail_url") or ""
        if not url:
            failed.append((short, "no detail_url"))
            continue
        if norm(short) in known:
            skipped.append(f"{short} (sudah ada)")
            continue
        try:
            html = get(url)
        except Exception as exc:  # noqa: BLE001
            failed.append((short, str(exc)))
            print(f"  [{i}/{len(players)}] GAGAL {short}: {exc}")
            continue

        soup = BeautifulSoup(html, "html.parser")
        fields = profile_fields(soup)
        history = history_rows(soup)
        full = fields["full_name"] or short
        if norm(full) in known:
            skipped.append(f"{short} -> {full} (nama berubah, sudah ada)")
            continue
        if not fields["club"] and not history:
            failed.append((short, "profile kosong"))
            print(f"  [{i}/{len(players)}] kosong {short}")
            continue

        photo = player.get("photo_local") or player.get("photo_url") or ""
        detail = {
            "name": short,
            "full_name": full,
            "detail_url": url,
            "scraped_at": now,
            "club": fields["club"] or "PERSIBO Bojonegoro",
            "position": fields["position"],
            "age": fields["age"],
            "country": fields["country"] or "Indonesia",
            "photo_url": photo,
            "statistics": {"appearances": 0, "goals": 0, "yellow_cards": 0, "red_cards": 0},
            "club_history": history,
            "base_team": "PERSIBO Bojonegoro",
        }
        known.add(norm(short))
        known.add(norm(full))
        added.append(detail)
        print(f"  [{i}/{len(players)}] {short:<16} {fields['position'] or '?':<10} {len(history)} riwayat -> {full}")

        time.sleep(0.3)

    if added:
        details.extend(added)
    filled = backfill_positions(details, players)
    if added or filled:
        DETAILS.write_text(json.dumps(details, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\nditambah {len(added)}, dilewati {len(skipped)}, gagal {len(failed)}, posisi diisi {filled}")
    for s in skipped:
        print(f"  skip: {s}")
    for name, reason in failed:
        print(f"  gagal: {name} ({reason})")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()