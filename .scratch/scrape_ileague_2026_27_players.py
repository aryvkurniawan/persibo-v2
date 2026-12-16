"""Scrape the Persibo 2026-27 squad list from the iLeague club page.

The club page cards each squad member's short name, shirt number, country,
appearances and age. Position and career history live on the per-player page and
are NOT part of the list, so they stay empty here (same as the 2025-26 file).

Run:
    python .scratch/scrape_ileague_2026_27_players.py            # fetch + write players.json
    npm run fetch-assets                                          # mirror photos + manifest
    python .scratch/scrape_ileague_2026_27_players.py --finalize # stamp photo_local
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
OUT = ROOT / "src/data/players.json"
CLUB_URL = "https://www.ileague.id/clubs/single/liga_nusantara_2026-27/PERSIBO_Bojonegoro"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def fetch(url):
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


def parse_squad(html):
    squad = html.split('id="squad"')[1].split('id="official"')[0]
    soup = BeautifulSoup(squad, "html.parser")
    players = []
    for item in soup.select(".item-player"):
        jersey = clean((item.select_one(".number-player") or "").get_text(" ", strip=True))
        name = clean((item.select_one('td[colspan="2"]') or "").get_text(" ", strip=True))
        detail_url = ""
        photo_url = ""
        img = item.select_one('a[href*="singleplayer"] img')
        if img:
            photo_url = img.get("src", "")
        for a in item.find_all("a", href=True):
            if "singleplayer" in a["href"]:
                detail_url = a["href"]
                break
        fields = {}
        for tr in item.select("table tr"):
            cells = [clean(c.get_text(" ", strip=True)) for c in tr.find_all("td")]
            if len(cells) == 2 and cells[0] in ("Negara", "Penampilan", "Usia"):
                fields[cells[0]] = cells[1]
        if not name:
            continue
        players.append({
            "name": name,
            "jersey_number": jersey,
            "country": fields.get("Negara", ""),
            "appearances": fields.get("Penampilan", "0"),
            "age": fields.get("Usia", ""),
            "position": "",
            "team": "PERSIBO Bojonegoro",
            "team_url": CLUB_URL,
            "detail_url": detail_url,
            "photo_url": photo_url,
            "scraped_at": datetime.now().astimezone().isoformat(),
        })
    return players


def main():
    now = datetime.now().astimezone().isoformat()

    if "--finalize" in sys.argv:
        players = json.loads(OUT.read_text(encoding="utf-8"))
        missing = []
        for p in players:
            if not p.get("photo_url", "").startswith("http"):
                continue
            local = ROOT / "public" / "img/players" / f"{slug(p['name'])}.jpg"
            if local.exists():
                p["photo_local"] = f"/img/players/{slug(p['name'])}.jpg"
            else:
                # iLeague has a dead photo URL for this player (404); blank it so
                # the site shows its placeholder instead of a broken <img>.
                p["photo_url"] = ""
                missing.append(p["name"])
        OUT.write_text(json.dumps(players, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"finalized photo_local for {len(players)} players; no photo for: {missing or 'none'}")
        return

    html = fetch(CLUB_URL)
    players = parse_squad(html)
    OUT.write_text(json.dumps(players, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(players)} players ({now})")
    for p in players:
        print(f"  #{p['jersey_number']:<3} {p['name']}")


if __name__ == "__main__":
    main()