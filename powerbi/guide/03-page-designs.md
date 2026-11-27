# Page designs: a good-looking multi-page report

This is the visual build sheet: what goes on each page, which fields it uses,
where to place it, and the exact wording for the explanation boxes. The
layout assumes a **1600 × 900** canvas and the dark theme in
`powerbi/theme/F1DarkMotorsport.json`.

## Design system

### Canvas and grid

- Canvas: 1600 × 900 (16:9). Page background `#14141B`.
- Outer margin: 32 px. Gaps between visuals: 12–16 px.
- Header band: height 72 px, fill `#22222C`, with a 4 px red line
  `#E10600` underneath.
- Card/visual background: `#22222C`; borders off; corner radius 8.
- Footer: 9 pt, color `#8C8C96`, at y = 868.

### Typography

- Page title: 20 pt Semibold, `#F2F2F2`.
- Page subtitle: 11 pt, `#B8B8C0` — one plain sentence, no F1 jargon.
- Visual titles: 12 pt Semibold, phrased as a question a human would ask.
- KPI value: 28–32 pt; KPI label: 9–10 pt uppercase, `#B8B8C0`.
- Body/notes: 9–10 pt, `#E8E8E8`.

### Color

- Background `#14141B`, cards `#22222C`, primary text `#F2F2F2`,
  secondary text `#B8B8C0`.
- Red `#E10600` is the only accent: header line, selected slice, key number.
  Do not make whole charts red; bars use the neutral gray `#9AA0A6` and only
  the highlighted item turns red.
- Data labels: white. Gridlines: off or 5% gray. Axes: `#B8B8C0`.

### Chart rules

- One message per visual; the title states the message.
- WINS = counts of races; use bars. TRENDS = seasons; use lines/columns.
- Turn off unnecessary axes, gridlines, and legends; label directly.
- Sort bars descending unless time is involved (then oldest → newest).
- Counts: no decimals. Points/rates: one decimal. Never mix currencies.
- Use the provided measures; never drag raw `points` and let it auto-sum.
- `N/A` text measures: cards, matrices, tables only — not chart values.

### Repeatable page frame

Every page: header band with title + plain-language subtitle, page-navigation
buttons at top right, footer with the source line:

> Source: supplied Formula 1 CSV snapshot, 2015–2024. Descriptive study; not a forecast.

## Page 1 — Overview

**Purpose:** answer "What is in this study and who performed best?"
**Teacher takeaway:** 10 seasons, 209 races, and a fair comparison of drivers
and teams, plus the season-end championship.

Layout:

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ Formula 1 Yearly Performance (title)                  [Overview][Yearly][Details] │
│ 10 seasons of races, wins, podiums and championships — plain-language view   │
│ ════════════════════════════════ red line ═══════════════════════════════   │
│ ┌──────────────┐ ┌─ Season: 2024 | Driver: All | Team: All | Circuit: All ─┐ │
│ │ FILTERS      │ │ [Races]     [Entries]     [Wins]      [Podiums]         │ │
│ │ Season  ▾    │ │                                                          │ │
│ │ Driver  ▾    │ │ ┌── Wins by driver ───────┐ ┌── Team comparison ─────┐ │ │
│ │ Team    ▾    │ │ │ bar chart              │ │ matrix                 │ │ │
│ │ Circuit ▾    │ │ └────────────────────────┘ └────────────────────────┘ │ │
│ │ [Reset]      │ │ Sprint races (2021–2024)                                 │ │
│ │ What this    │ │ [Sprint races][Sprint wins][Sprint podiums][note]        │ │
│ │ page shows…  │ │ Full-season standings (season-end)                       │ │
│ └──────────────┘ │ [driver table]                [constructor table]        │ │
└──────────────────────────────────────────────────────────────────────────────┘
```

| Element | Type | Position (x, y, w, h) | Fields / values | Details |
| --- | --- | --- | --- | --- |
| Header text | Text box | 32, 14, 900, 28 | Title | 20 pt Semibold. |
| Subtitle | Text box | 32, 42, 900, 22 | Plain sentence | 11 pt `#B8B8C0`. |
| Nav buttons | Page navigator | 1194, 18, 374, 36 | All three pages | Dark fill, white text. |
| Filter panel label | Text box | 40, 108, 224, 20 | "FILTERS" | 9 pt, letter-spaced. |
| Season slicer | Slicer (dropdown) | 40, 132, 224, 64 | `DimSeason[year]` | Single select. |
| Driver slicer | Slicer (dropdown) | 40, 204, 224, 64 | `DimDriver[Driver]` | Multi-select allowed. |
| Team slicer | Slicer (dropdown) | 40, 276, 224, 64 | `DimConstructor[Team]` | Displays teams as "Team". |
| Circuit slicer | Slicer (dropdown) | 40, 348, 224, 64 | `DimCircuit[name]` | — |
| Reset button | Button | 40, 420, 224, 36 | Bookmark **Reset Overview** | Restores defaults. |
| Explainer box | Text box | 40, 468, 224, 356 | Copy under the layout | 9 pt. |
| Context bar | Card | 288, 100, 1280, 36 | `Overview Selection Context` | No title, 10 pt. |
| KPI card 1 | Card | 288, 148, 308, 96 | `Grand Prix Race Count` | Label "GRAND PRIX RACES IN VIEW". |
| KPI card 2 | Card | 612, 148, 308, 96 | `Grand Prix Entry Count` | Label "DRIVER ENTRIES IN VIEW". |
| KPI card 3 | Card | 936, 148, 308, 96 | `Grand Prix Win Count` | Label "GRAND PRIX WINS IN VIEW". |
| KPI card 4 | Card | 1260, 148, 308, 96 | `Grand Prix Podium Finish Count` | Label "PODIUM FINISHES IN VIEW". |
| Wins chart | Clustered bar | 288, 260, 620, 252 | Axis `DimDriver[Driver]`; value `Grand Prix Win Count` | Title "Who won the most Grand Prix races?"; sort desc; Top N filter 12 by win count; data labels on. |
| Team matrix | Matrix | 924, 260, 644, 252 | Rows `DimConstructor[Team]`; values `Team Race Appearance Count`, `Grand Prix Win Count`, `Team Win Rate`, `Team Podium Race Count`, `Team Podium-Race Rate`, `Grand Prix Podium Finish Count` | Rename headers for the visual to "Races", "Wins", "Win %", "Podium races", "Podium-race %", "Podium finishes"; sort by wins desc; totals off. |
| Sprint header | Text box | 288, 524, 660, 24 | "Sprint races — a separate, shorter event (2021–2024)" | 12 pt Semibold. |
| Sprint cards | 3 × Card | 288/496/704, 552, 196, 100 | `Sprint Race Count`, `Sprint Win Count`, `Sprint Podium Finish Count` | Labels "SPRINT RACES", "SPRINT WINS", "SPRINT PODIUMS". |
| Sprint note | Card | 912, 552, 656, 100 | `Sprint Availability Note` | Explains no-sprint seasons. |
| Standings header | Text box | 288, 664, 1280, 24 | "Full-season standings — season-end championship points (race/circuit filters do not change them)" | 12 pt. |
| Driver standings | Table | 288, 692, 620, 172 | `DimDriver[Driver]`, `Driver Championship Position`, `Driver Championship Points` | Title "Driver championship (top 10)"; Top N filter position ≤ 10; sort by position. |
| Constructor standings | Table | 924, 692, 644, 172 | `DimConstructor[Team]`, `Constructor Championship Position`, `Constructor Championship Points` | Title "Team championship (top 10)"; Top N 10; sort by position. |

Explainer box copy (paste as text, 9 pt):

> **What this page shows**
> A Grand Prix is the main race of a weekend. Each row in the data is one
> driver's participation — a retirement still counts as an entry.
> A podium is a top-three finish. "Team" is the constructor, the team that
> runs the cars (two drivers per team).
> Rates divide by what the driver or team actually entered, so seasons with
> more races stay comparable.
> N/A means a value is not defined here — it is never zero.
> Grand Prix and sprint results are separate events and are never added
> together.

**Why these visuals:** cards give the scale; the bar chart shows the headline
question "who wins?"; the matrix is the fair team comparison (appearances vs
entries vs outcomes); the sprint strip proves the event types stay separate;
the standings strip shows the official season result.

## Page 2 — Yearly Comparisons

**Purpose:** answer "How did the selected season compare with the year
before, and how has performance moved across ten seasons?"
**Teacher takeaway:** the page opens on 2024 vs 2023, changes are shown in
percent for totals and percentage points for rates, and missing comparisons
are N/A rather than fake zeros.

Layout:

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ Yearly Comparisons (title)                            [Overview][Yearly][Details] │
│ Compare one season with the year before — totals in %, rates in points       │
│ ════════════════════════════════ red line ═══════════════════════════════   │
│ ┌──────────────┐ ┌─ Season 2024 versus season 2023 ─────────────────────────┐ │
│ │ COMPARE      │ │ Season exposure: [GP races][GP races prev][Sprint][prev] │ │
│ │ Season  ▾    │ │ ┌ GP points ─────┐ ┌ Sprint points ─┐                    │ │
│ │ [Reset]      │ │ │ sel | prev | % │ │ sel | prev | % │                    │ │
│ │ Driver  ▾    │ │ ├ Driver champ ──┤ ├ Team champ ────┤                    │ │
│ │ Team    ▾    │ │ │ sel | prev | % │ │ sel | prev | % │                    │ │
│ │ What this    │ │ ┌ Points by season ──────┐ ┌ Wins & podiums by season ┐ │ │
│ │              │ │ ┌ Points by season ──────┐ ┌ Wins & podiums by season ┐ │ │
│ │              │ │ └────────────────────────┘ └─────────────────────────┘ │ │
│ │              │ │ ┌ Driver comparison ─────┐ ┌ Team comparison ────────┐ │ │
│ │              │ │ └────────────────────────┘ └─────────────────────────┘ │ │
│ └──────────────┘ └─────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────┘
```

| Element | Type | Position (x, y, w, h) | Fields / values | Details |
| --- | --- | --- | --- | --- |
| Compare label | Text box | 40, 108, 224, 20 | "COMPARE" | 9 pt. |
| Season slicer | Slicer (dropdown) | 40, 132, 224, 64 | `YearComparison[year]` | **Single select**, default 2024. |
| Reset button | Button | 40, 204, 224, 36 | Bookmark **Reset Yearly Comparisons** | Returns to 2024. |
| Driver slicer | Slicer (dropdown) | 40, 252, 224, 64 | `DimDriver[Driver]` | Narrows the result comparisons to one driver. |
| Team slicer | Slicer (dropdown) | 40, 324, 224, 64 | `DimConstructor[Team]` | Narrows the result comparisons to one Team. |
| Explainer box | Text box | 40, 400, 224, 424 | Copy under the layout | 9 pt. |
| Context bar | Card | 288, 100, 1280, 36 | `Comparison Selection Note` | Shows "Season 2024 versus season 2023." |
| Exposure matrix | Matrix | 288, 144, 1280, 64 | Values `Selected Season Grand Prix Race Count`, `Previous Year Grand Prix Race Count`, `Selected Season Sprint Race Count`, `Previous Year Sprint Race Count` | Title "Season exposure — race and sprint counts"; rename headers "GP races (selected)", "GP races (previous)", "Sprints (selected)", "Sprints (previous)". |
| GP points panel | Matrix | 288, 216, 628, 92 | `Selected Season Grand Prix Result Points`, `Previous Year Grand Prix Result Points`, `Grand Prix Result Points Change %` | Title "Grand Prix result points"; headers "2024", "2023", "Change". |
| Sprint points panel | Matrix | 932, 216, 628, 92 | Selected/previous sprint result points + `Sprint Result Points Change %` | Title "Sprint result points". |
| Driver champ panel | Matrix | 288, 316, 628, 92 | Selected/previous driver championship points + change % | Title "Driver championship points". |
| Team champ panel | Matrix | 932, 316, 628, 92 | Selected/previous constructor championship points + change % | Title "Team championship points". |
| Points trend | Column + line chart | 288, 416, 620, 184 | Axis `DimSeason[year]`; column `Grand Prix Result Points`; line `Sprint Result Points` | Title "Grand Prix and sprint points by season"; both series visible; distinct colors; legend at top. |
| Wins/podium trend | Line chart | 924, 416, 644, 184 | Axis `DimSeason[year]`; values `Grand Prix Win Count`, `Grand Prix Podium Finish Count` | Title "Wins and podium finishes by season". |
| Driver comparison | Matrix | 288, 612, 620, 236 | Rows `DimDriver[Driver]`; values `Selected Season Driver Win Rate`, `Previous Year Driver Win Rate`, `Driver Win Rate Change (pp)`, `Selected Season Driver Podium Rate`, `Previous Year Driver Podium Rate`, `Driver Podium Rate Change (pp)` | Title "Driver rates — selected vs previous season"; headers "Win % (2024)", "Win % (2023)", "Δ pp", "Podium % (2024)", "Podium % (2023)", "Δ pp"; sort by selected win rate desc; Top N 10. |
| Team comparison | Matrix | 924, 612, 644, 236 | Rows `DimConstructor[Team]`; values selected/previous win rate + pp, selected/previous podium-race rate + pp | Title "Team rates — selected vs previous season"; sort by selected win rate desc. |

Explainer box copy:

> **How to read this page**
> The season at the top is the one being compared. The "previous" side is
> always the calendar year before it — for 2025 there would be no data, and
> for 2015 the previous-year comparison is N/A because the study starts in
> 2015.
> **% change** is used for totals (points, championships) and needs a
> non-zero previous value.
> **pp** means percentage points: a win rate moving from 25% to 30% rose by
> 5 pp, not 5%.
> A driver or team with no participation in the previous season shows N/A,
> never 0.
> Grand Prix points, sprint points, and championship points are three
> different things and are never added together.

**Interaction note:** the top panels and the two comparison matrices respond
to the comparator. The trend charts use the whole study and are not filtered
by the comparator — that is intentional: the trend is the context for the
comparison. The Driver and Team slicers narrow the result measures
consistently on the page, and the trend charts then show that competitor's
season-by-season values. The championship panels keep their clearly labeled
full-season scope: a race or circuit selection does not change them, and a
Team selection does not move a driver's championship total.

**Default:** 2024 selected in `YearComparison[year]`, so the page opens at
2024 versus 2023. Verify that the reset bookmark returns to exactly this
state.

## Page 3 — Race Details

**Purpose:** answer "Show me the actual records behind a number."
**Teacher takeaway:** drill-through turns a summary into evidence; missing
numbers are N/A while the recorded outcome remains visible.

| Element | Type | Position (x, y, w, h) | Fields / values | Details |
| --- | --- | --- | --- | --- |
| Context bar | Card | 32, 100, 1536, 36 | `Overview Selection Context` | Shows the incoming drill-through context. |
| Back button | Button (Back) | 32, 148, 160, 36 | Built-in Back action | "← Back". |
| GP section label | Text box | 32, 196, 1536, 24 | "GRAND PRIX RESULTS — one row per recorded driver/race entry" | 12 pt. |
| GP table | Table | 32, 220, 1536, 280 | `DimRace[name]`, `DimSeason[year]`, `DimRace[date]`, `DimDriver[Driver]`, `DimConstructor[Team]`, `DimStatus[status]`, `Grand Prix Finishing Position Display`, `Grand Prix Result Points Display` | Sort by season desc, race, position. |
| Sprint section label | Text box | 32, 516, 1536, 24 | "SPRINT RESULTS — a separate event type; never mixed with Grand Prix totals" | 12 pt. |
| Sprint table | Table | 32, 540, 1536, 210 | Same columns with `Sprint Finishing Position Display`, `Sprint Result Points Display` | Sprint data exists only 2021–2024. |
| Explainer box | Text box | 32, 764, 1536, 80 | Copy under the table | 9 pt. |

Explainer box copy:

> **Why some cells say N/A**
> A driver who retires, is disqualified, or is not classified has no
> finishing position — that is a missing number, not a zero. The recorded
> outcome (for example "Accident" or "Disqualified") stays visible, and the
> entry still counts in participation totals.
> Every row is an entry, not a confirmed start. Grand Prix and sprint
> records are listed separately and are never added together.

**Drill-through setup** (from `01-build-guide.md`): add `DimDriver[driverId]`,
`DimConstructor[constructorId]`, `DimSeason[year]`, `DimRace[raceId]` to the
page's Drill through well. Then right-click a bar or row on Overview/Yearly
Comparisons > Drill through to land here with the same context.

## Making it look good — checklist

- **Align to a grid.** Use x = 32, 288, 924, and width 620/628/644. Use
  Format > Align > Left/Top and Distribute horizontally.
- **Consistent cards.** Same fill, no borders, same corner radius, same
  padding, no shadows.
- **Hierarchy.** One big title, one plain subtitle, KPI numbers large, all
  other text small. A viewer should read the page in that order.
- **Restraint.** Red only for the header line, the selected slice, and one
  highlighted number or bar. Every other chart color is gray/white.
- **No decoration.** No background pictures, no 3-D, no pie charts with many
  slices, no default blue/orange palette left visible.
- **Numbers readable.** Counts with thousands separators, points/rates to one
  decimal, percentages with `%`, rate changes with `pp`.
- **Teacher-proof labels.** Titles are questions ("Who won the most Grand
  Prix races?"), subtitles explain the page in one sentence, and every page
  has a "What this page shows" box. Say "Team", not "constructor", in
  visual titles.
- **Every rate has a name next to it.** Never show a lone win rate card with
  no driver or team selected.
- **Empty context is explained.** When nothing is selected or a season has
  no sprints, the page says so through the availability/selection notes.

## Final visual acceptance

- [ ] Three pages, consistent frame, dark theme, red accents only.
- [ ] Overview: KPIs, wins chart, team matrix, sprint strip, standings strip.
- [ ] Yearly Comparisons: exposure, four comparison panels, two trend
      charts, driver/team rate matrices, 2024 default.
- [ ] Race Details: GP table, sprint table, N/A explanation, Back button.
- [ ] Page navigation on every page; reset buttons restore defaults.
- [ ] Drill-through works from both summary pages.
- [ ] Every number matches `validate_final.py` and `03`/`model.md`.
