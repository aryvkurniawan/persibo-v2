// Scrapes one iLeague match detail into src/data/seasons/2025-26/matchDetails.json.
//
//   node .scratch/scrape-match.mjs 2025-12-23
//
// Only adds/updates the entry for that date; other entries are left untouched.
// Fields iLeague does not publish are left out rather than filled with guesses.
import { chromium } from 'playwright-core';
import { readFileSync, writeFileSync } from 'fs';

const DATE_ARG = process.argv[2];
if (!DATE_ARG) {
  console.error('usage: node .scratch/scrape-match.mjs YYYY-MM-DD');
  process.exit(1);
}

const URL =
  process.argv[3] ??
  `https://www.ileague.id/result/detail/LIGA_NUSANTARA_2025-26/${DATE_ARG}/PERSIBO_Bojonegoro/PERSIKUTIM_United`;

const browser = await chromium.launch({ channel: 'chrome', headless: true });
const page = await browser.newPage({ viewport: { width: 1400, height: 1400 } });
await page.goto(URL, { waitUntil: 'networkidle' });
await new Promise((r) => setTimeout(r, 2000));

const raw = await page.evaluate(() => {
  const txt = (el) => (el?.innerText ?? '').replace(/\s+/g, ' ').trim();

  // Header: "Selasa, 23 Desember 2025  Stadion UNS , Solo"
  const header = txt(document.querySelector('.match-hero, .section-title.single-result, .match-detail-header'));
  const bodyText = document.body.innerText;

  // Scorers / cards live in .match-hero-team ul li, each with an <i> icon.
  const sideLists = Array.from(document.querySelectorAll('.match-hero-team')).map((team) => ({
    name: txt(team.querySelector('.match-hero-name')),
    items: Array.from(team.querySelectorAll('ul li')).map((li) => {
      const icon = li.querySelector('i');
      const cls = icon?.className ?? '';
      const bg = icon?.style?.backgroundColor ?? '';
      const kind = /futbol/.test(cls) ? 'goal' : /square/.test(cls) ? (bg.includes('red') ? 'red_card' : 'yellow_card') : 'other';
      const text = txt(li);
      const m = text.match(/^(.*?)\s+(\d+(?:\+\d+)?)'?\s*$/);
      return { kind, name: m ? m[1].trim() : text, minute: m ? m[2] : '' };
    }),
  }));

  const scoreEl = Array.from(document.querySelectorAll('div')).find((d) => /^\d+\s*:\s*\d+$/.test(txt(d)));
  const scoreText = scoreEl ? txt(scoreEl) : '';

  const kickoff = bodyText.match(/Kick Off\s+(\d{1,2}:\d{2})/i)?.[1] ?? '';
  const venue = bodyText.match(/Stadion\s+([^,\n]+(?:,\s*[^\n]+)?)/i)?.[1]?.trim() ?? '';
  const dateLine = bodyText.match(/(Senin|Selasa|Rabu|Kamis|Jumat|Sabtu|Minggu),\s*\d{1,2}\s+\w+\s+\d{4}/)?.[0] ?? '';

  // Lineups: pitch players carry number + name + position.
  // Lineup.astro groups by Indonesian position names; raw iLeague gives GK/LB/CB…
  const POSITION_GROUPS = {
    GK: 'Penjaga Gawang',
    SW: 'Belakang', LB: 'Belakang', CB: 'Belakang', RB: 'Belakang', LWB: 'Belakang', RWB: 'Belakang',
    DM: 'Gelandang', CM: 'Gelandang', LM: 'Gelandang', RM: 'Gelandang', AM: 'Gelandang',
    CF: 'Penyerang', ST: 'Penyerang', SS: 'Penyerang', LWF: 'Penyerang', RWF: 'Penyerang',
  };
  const toGroup = (pos) => POSITION_GROUPS[(pos || '').trim().toUpperCase()] ?? null;

  const readSide = (sel) => {
    const root = document.querySelector(sel);
    if (!root) return [];
    return Array.from(root.querySelectorAll('span.player')).map((p) => {
      const num = (p.childNodes[0]?.textContent ?? '').trim();
      return {
        jersey_number: Number(num) || 0,
        name: txt(p.querySelector('strong')),
        position: toGroup(txt(p.querySelector('small'))),
      };
    });
  };

  const officials = {};
  const perangkat = document.querySelector('#perangkat');
  if (perangkat) {
    const lines = perangkat.innerText.split('\n').map((s) => s.replace(/\s+/g, ' ').trim()).filter(Boolean);
    const map = {
      'Pengawas Pertandingan': 'match_commissioner',
      Wasit: 'referee',
      'Asisten Wasit 1': 'assistant_referee_1',
      'Asisten Wasit 2': 'assistant_referee_2',
      'Wasit Keempat': 'fourth_official',
    };
    for (let i = 0; i < lines.length; i++) {
      const key = map[lines[i]];
      // "HERI  Histori" — the trailing link label is not part of the name.
      if (key && lines[i + 1] && !map[lines[i + 1]]) officials[key] = lines[i + 1].replace(/\s+Histori$/i, '').trim();
    }
  }

  return {
    header,
    dateLine,
    venue,
    kickoff,
    scoreText,
    sides: sideLists,
    homeXi: readSide('.home-team'),
    awayXi: readSide('.visitor-team'),
    officials,
    hasStats: /\d+%/.test(document.querySelector('#stats')?.innerText ?? ''),
  };
});

await browser.close();

const [homeScore, awayScore] = (raw.scoreText || '0:0').split(':').map((n) => Number(n.trim()));
const home = raw.sides[0] ?? { name: '', items: [] };
const away = raw.sides[1] ?? { name: '', items: [] };

const events = [
  ...home.items.map((i) => ({ ...i, team: home.name })),
  ...away.items.map((i) => ({ ...i, team: away.name })),
]
  .filter((i) => i.kind === 'goal' || i.kind === 'yellow_card' || i.kind === 'red_card')
  .sort((a, b) => Number(a.minute) - Number(b.minute))
  .map((i) => ({ minute: i.minute, player: i.name, type: i.kind, team: i.team }));

// Cards live on the player, not as separate events, in this schema.
const withCards = (players, items, teamName) =>
  players.map((p) => {
    const cards = items
      .filter((i) => i.name.toUpperCase() === p.name.toUpperCase() && /card/.test(i.kind))
      .map((i) => (i.kind === 'red_card' ? 'red' : 'yellow'));
    return cards.length ? { ...p, cards } : p;
  });

const pad = (n) => String(n).padStart(2, '0');
const isoDate = DATE_ARG;

const entry = {
  match_url: URL,
  scraped_at: new Date().toISOString(),
  date: raw.dateLine,
  venue: raw.venue.replace(/\s+,/g, ',').replace(/\s{2,}/g, ' ').trim(),
  home_team: home.name.toUpperCase(),
  away_team: away.name.toUpperCase(),
  score: `${homeScore}:${awayScore}`,
  home_score: homeScore,
  away_score: awayScore,
  lineups: {
    home_team: {
      starting_xi: withCards(raw.homeXi, home.items, home.name),
      substitutes: [],
      coach: '',
    },
    away_team: {
      starting_xi: withCards(raw.awayXi, away.items, away.name),
      substitutes: [],
      coach: '',
    },
  },
  events,
  statistics: {},
  officials: raw.officials,
  kickoff_time: raw.kickoff,
  base_team: home.name,
};

const path = 'src/data/seasons/2025-26/matchDetails.json';
const all = JSON.parse(readFileSync(path, 'utf8'));
const idx = all.findIndex((m) => m.date && m.date.includes(isoDate.slice(8)) && m.date.includes('Desember 2025'));
const existing = all.findIndex((m) => m.match_url === URL);
if (existing >= 0) all[existing] = entry;
else if (idx >= 0) all[idx] = entry;
else all.push(entry);

writeFileSync(path, JSON.stringify(all, null, 2) + '\n');
console.log(JSON.stringify({ events, officials: raw.officials, hasStats: raw.hasStats, xi: [raw.homeXi.length, raw.awayXi.length] }, null, 1));
console.log(`entries now: ${all.length} → ${path}`);
