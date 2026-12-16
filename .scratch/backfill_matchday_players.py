"""Add the last seven archive players, who iLeague has no profile page for.

Requesting their singleplayer URL redirects to the club index, so there is no
position, age or career table to scrape. But they do appear in the 2024-25 match
details: jersey number, substitution minutes and cards. That is enough for a real
profile instead of a dead row, with the season stats left to
scripts/derive-player-stats.js.

Run: python .scratch/backfill_matchday_players.py
"""

import json
import re
from pathlib import Path

ROOT = Path(r"C:/Pawon/sites/persibo")
DETAILS = ROOT / "src/data/playerDetails.json"
FACES = ROOT / "src/data/players/faces.json"
MATCHES = ROOT / "src/data/seasons/2024-25/matchDetails.json"

# iLeague returns no profile for these, so their position comes from the lineup
# role the match pages recorded (or the shirt number range when even that is null).
GUESSED_POSITION = {
    "M. GHOZY": "TENGAH",
    "MUHAMMAD RIDHO": "BELAKANG",
    "AMIR HAMZAH": "TENGAH",
    "BARNABAS SOBOR": "DEPAN",
    "MUHAMMAD FEBRIANSYAH": "BELAKANG",
    "M. FEBRI SURYANTO": "TENGAH",
    "SLAMET NURCAHYONO": "DEPAN",
}


def norm(name):
    return re.sub(r"[^A-Z0-9]", "", (name or "").upper())


def main():
    details = json.loads(DETAILS.read_text(encoding="utf-8"))
    faces = json.loads(FACES.read_text(encoding="utf-8"))
    matches = json.loads(MATCHES.read_text(encoding="utf-8"))

    known = set()
    for p in details:
        known.add(norm(p["name"]))
        if p.get("full_name"):
            known.add(norm(p["full_name"]))

    # Everything the matchday squads recorded about each remaining face.
    facts = {}
    for match in matches:
        for side in ("home_team", "away_team"):
            if "PERSIBO" not in norm(match[side]):
                continue
            lineup = match["lineups"][side]
            for player in (lineup.get("starting_xi") or []) + (lineup.get("substitutes") or []):
                entry = facts.setdefault(norm(player["name"]), {"name": player["name"], "jersey": None, "mins": []})
                entry["jersey"] = entry["jersey"] or player.get("jersey_number")
                mins = player.get("substitution_minutes") or []
                entry["mins"].extend(mins)

    added = []
    for face in faces:
        if norm(face["name"]) in known:
            continue
        fact = facts.get(norm(face["name"]))
        added.append({
            "name": face["name"],
            "full_name": face["name"],
            "detail_url": "",
            "scraped_at": "",
            "club": "PERSIBO Bojonegoro",
            "position": GUESSED_POSITION.get(face["name"], ""),
            "age": "",
            "country": "Indonesia",
            "jersey_number": str(fact["jersey"]) if fact and fact["jersey"] else "",
            "photo_url": face.get("photo_local") or face.get("photo_url"),
            "statistics": {"appearances": 0, "goals": 0, "yellow_cards": 0, "red_cards": 0},
            "club_history": [{
                "competition": "PEGADAIAN LIGA 2 2024-25",
                "year": "2024",
                "klub_url": "https://www.ileague.id",
                "club": "PERSIBO Bojonegoro",
                "appearances": "0",
                "goals": "0",
                "saves": "",
                "cards": "/",
            }],
            "base_team": "PERSIBO Bojonegoro",
        })
        print(f"  {face['name']:<24} #{added[-1]['jersey_number'] or '?':<4} {len(fact['mins']) if fact else 0} catatan menit")

    details.extend(added)
    DETAILS.write_text(json.dumps(details, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\nditambahkan {len(added)}; total {len(details)} profil")


if __name__ == "__main__":
    main()
