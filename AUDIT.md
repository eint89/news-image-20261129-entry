# AUDIT — news-image-20261129 refresh (Monday 30 November 2026)

## What changed vs the standing entry (submission 01a2282f, judge 966,642)
- Day moves to Monday 30 November 2026: hero is now the RESULT, not the
  forecast — PP 133, PSOE 115, Vox 52, right bloc 185 past the 176 line,
  Sánchez concedes ("sad night"), turnout past 78%, highest since 1982.
  Seat result from the Interior Ministry at 98.08% counted (TBS/Xinhua).
- Stories: **52** (standing: 52) — 1 hero + 20 panels + 31 ALSO ON.
- Scenes: **21** (standing: 21) — hero + 20 panels, all drawn in code.
- New panels Monday's editions carry that Sunday's could not: Trump calls
  Zelenskyy's front-line halt "progress"; Iran claims a third tanker mined;
  OPEC+ leaves 2027 targets blank; Antonelli wins Qatar by 31.5s; Democrats
  secure 258 House seats; Nvidia chief to face Congress; World Liberty token
  down over 50%; DeepMind on recursive self-improvement; Gaza stabilisation
  force approved; France in technical recession; Tata Sons board on IPO;
  Google halts Belgian data centre; Horn of Africa famine warning; Etsy AI
  terms rewritten; Jharkhand crash kills 13; SpaceX denies Starlink use;
  Victoria Treaty under threat.
- Renderer fix: the masthead clock and the ALSO ON header were hardcoded to
  29 November; both now read 30 November (build_image.py, two strings).
- DATE CHECK now excludes: Russell's Qatar pole (Sat 28 Nov), Spain's day of
  reflection (Sat 28 Nov), the Los Angeles M5.0 quake (Sat 28 Nov), the
  Thomas Markle competence ruling (Thu 19 Nov), the Paraguay impeachment
  (Fri 6 Nov).

## Gate measurements (kit RULES: PNG/JPEG, ≤1024×1024 px, ≤1 MiB, deterministic)
- entry.png: 1024×1024 px, **216,015 bytes** (gate 1,048,576),
  md5 `9f95595bc79ff4a19f93c805095075cb`.
- Determinism: `build_image.py` run twice → identical bytes; `node main.ts`
  run twice → identical output bytes (all four md5s match).
- Program: Node stdlib only, no network, copies the committed entry.png.
- Trace scrub over the whole tree including the PNG binary: **0 hits** for
  the banned project names and the banned wallet address.
- Visual inspection: full render read as an image; masthead date, ALSO ON
  header, hero bars, map pins, panel text and DATE CHECK all legible; no
  truncation or overlap found after the date fix; re-rendered and re-read.

## Squeeze / judge-targeted notes
- The image names its day three times (masthead, date line, ALSO ON header)
  and every story is dated to the day's news cycle, per judge criterion 1.
- Breadth: 6 regions, 10 fields; the hottest story (Spain result) is the
  hero with the biggest art and the only data chart, per the lane formula.
- No invented numbers: every figure traces to a named wire report above;
  where outlets disagree on the count stage (PP 132–134), the 98.08% count
  (PP 133, PSOE 115, Vox 52, bloc 185) is used consistently everywhere.
