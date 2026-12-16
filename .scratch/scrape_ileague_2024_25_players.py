"""Fill the 2024-25 profiles that only the archive knows about.

src/data/players/faces.json lists 64 players who have worn the shirt, but
playerDetails.json only holds the 30 from the 2025-26 squad. iLeague still serves
the 2024-25 profile pages, so the other 34 can get a real page instead of a
dead name in the table.

Writes src/data/playerDetails.json, adding missing entries only. Existing
records are left alone: scripts/derive-player-stats.js owns their numbers.

Run: python .scratch/scrape_ileague_2024_25_players.py
"""

import json
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(r"C:/Pawon/sites/persibo")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
COMP = "pegadaian_liga_2_2024-25"
DETAILS = ROOT / "src/data/playerDetails.json"
FACES = ROOT / "src/data/players/faces.json"

now = datetime.now().isoformat()


def get(url):
    last = None
    for attempt in range(4):
        cmd = ["curl", "-sS", "-L", "-m", "60", "-A", UA, url]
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
    return re.sub(r"[^A-Z0-9]", "", (name or "").upper())


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def slug_for(name):
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def profile_fields(soup):
    """Klub / Posisi / Usia / Negara sit in a two-column label-value table."""
    fields = {}
    for tr in soup.find_all("tr"):
        cells = [clean(c.get_text(" ", strip=True)) for c in tr.find_all(["td", "th"])]
        if len(cells) >= 2 and cells[0] in ("Klub", "Posisi", "Usia", "Negara"):
            fields[cells[0]] = cells[1]
    return fields


def history_rows(soup):
    """The career table: Kompetisi | Tahun | Klub | Penampilan | Gol | ... """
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


def main():
    details = json.loads(DETAILS.read_text(encoding="utf-8"))
    faces = json.loads(FACES.read_text(encoding="utf-8"))
    known = set()
    for p in details:
        known.add(norm(p["name"]))
        if p.get("full_name"):
            known.add(norm(p["full_name"]))

    todo = [f for f in faces if norm(f["name"]) not in known]
    print(f"{len(faces)} wajah, {len(known)} sudah punya profil, {len(todo)} menyusul")

    added, failed = [], []
    for i, face in enumerate(todo, 1):
        name = face["name"]
        url = f"https://www.ileague.id/clubs/singleplayer/{COMP}/{slug_for(name)}"
        try:
            html = get(url)
        except Exception as exc:  # noqa: BLE001
            print(f"  [{i}/{len(todo)}] GAGAL {name}: {exc}")
            failed.append(name)
            continue

        soup = BeautifulSoup(html, "html.parser")
        fields = profile_fields(soup)
        history = history_rows(soup)
        if not fields:
            print(f"  [{i}/{len(todo)}] kosong {name}")
            failed.append(name)
            continue

        # Keep the archive's own photo: it is already downloaded under /img/players.
        added.append({
            "name": name,
            "full_name": name,
            "detail_url": url,
            "scraped_at": now,
            "club": fields.get("Klub", "PERSIBO Bojonegoro"),
            "position": fields.get("Posisi", ""),
            "age": fields.get("Usia", ""),
            "country": fields.get("Negara", "Indonesia"),
            "photo_url": face.get("photo_local") or face.get("photo_url"),
            "statistics": {"appearances": 0, "goals": 0, "yellow_cards": 0, "red_cards": 0},
            "club_history": history,
            "base_team": "PERSIBO Bojonegoro",
        })
        print(f"  [{i}/{len(todo)}] {name:<34} {fields.get('Posisi','?'):<12} {len(history)} riwayat")

    details.extend(added)
    DETAILS.write_text(json.dumps(details, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\nditambahkan {len(added)}, gagal {len(failed)}")
    if failed:
        print("gagal:", ", ".join(failed))
        sys.exit(1)


if __name__ == "__main__":
    main()
