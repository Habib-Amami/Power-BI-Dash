# Formula 1 Yearly Performance Dashboard

Explanatory report for the Power BI coursework submission (2015–2024
descriptive study).

## 1. Objective

The dashboard helps an F1 analyst compare drivers and teams across the
2015–2024 seasons and understand how performance evolves. It shows race
participation, Grand Prix wins, podium finishes, participation-based rates,
result points, and season-end championship standings, with yearly trends and
a selected-season comparison against the immediately preceding year. The
scope is descriptive: no forecasts, no lap-by-lap pace or pit-stop analysis,
and no merged team lineages.

## 2. Data sources

The input is the supplied local Formula 1 CSV snapshot in `data/raw/`,
covering 1950–2024; the analytical study restricts itself to 2015–2024. The
used tables are `races`, `results`, `sprint_results`, `driver_standings`,
`constructor_standings`, `drivers`, `constructors`, `circuits`, and `status`.
The snapshot's original download source and license are unverified, so this
report makes no claim about provenance. Raw CSV files are never modified:
every transformation happens at import time in Power Query.

## 3. Transformations

A shared `fxLoadCsv` function loads each CSV from a single configurable
folder parameter (`pDataFolder`), promotes headers, converts `\N` and empty
cells to missing values, and applies types. The preparation:

- Keeps every source identifier and preserves all in-scope records; nothing
  is deleted for having a missing value.
- Scopes races to 2015–2024 and joins facts to that race calendar, which
  keeps out-of-scope seasons out of the model.
- Splits the three grains: `FactGrandPrixEntries` (one row per recorded
  driver/race result), `FactSprintResults` (one row per sprint result), and
  the season-end standings facts.
- Selects only the final-round standings snapshot per season (223 driver and
  101 constructor rows), so cumulative snapshots are never summed across
  rounds.

The study window contains 209 Grand Prix races and 4,219 driver entries with
unique driver/race pairs. Fractional result points survive (three rows,
including a 12.5-point half-distance race). Entries with missing
measurements stay available: 641 entries have a missing classified position
(they keep their recorded status), and 2,013 entries have a missing
finishing time.

## 4. Model

Dimensions (`DimRace`, `DimDriver`, `DimConstructor`, `DimCircuit`,
`DimStatus`, `DimSeason`) relate to the fact tables in a single-direction
star schema:

- `FactGrandPrixEntries` and `FactSprintResults` hang off race, driver,
  constructor, and (where applicable) status dimensions.
- `DimSeason` (distinct years) drives the shared season slicer and also
  relates to the standings facts. Race and circuit filters therefore reach
  race-result measures but cannot flow into the season-end standings, which
  keeps full-season championship meaning intact.
- Driver and constructor standings are separate facts: a Team selection
  cannot reattribute a driver's championship total.
- `YearComparison` is a deliberately disconnected year selector used by the
  Yearly Comparisons page.

The Grand Prix fact is marked as the report's main fact table. `DimDriver`
is never related directly to `DimConstructor`; result rows connect them.

## 5. Indicators

Key measures (DAX definitions are in `powerbi/measures/`):

- Participation: Grand Prix race count (209 unfiltered; 24 in 2024) and
  entry count (4,219; 479 in 2024). An entry is a recorded driver/race
  result, including retirements, withdrawals, and disqualifications; labels
  never claim confirmed starts.
- Results: Grand Prix wins (209; 24 in 2024) and podium finishes (627; 72 in
  2024) read from recorded classified finishing positions; Grand Prix result
  points (21,171.5) keep fractional values.
- Driver rates: win rate and podium rate divide by the driver's Grand Prix
  entries.
- Team rates: a team race appearance counts a race once per constructor, so
  Red Bull's 48 driver entries in 2024 are 24 appearances. Team win rate
  divides wins by appearances; the team podium-race rate divides races with
  at least one team podium by appearances, so two podium finishes in one
  race contribute one team podium race.
- Sprint measures are fully separate: 18 sprint races, 360 sprint result
  rows, 6 sprint wins and 18 podium finishes in 2024. Sprint outcomes never
  change Grand Prix totals or rate denominators.
- Season-end championship: driver and constructor points and positions come
  from the supplied final snapshots. Verstappen took the 2024 title with 437
  points; McLaren led the 2024 constructors with 666. Championship points
  are never rebuilt from result-point sums: Force India's 2018 total is 52
  championship points while its recorded results sum to 111, and Racing
  Point's 2020 figures are 195 versus 210. Both differences are preserved
  without inventing causes.
- Yearly comparison: a selected season is compared with the immediately
  preceding calendar year through the disconnected selector; the page opens
  at 2024 versus 2023. Percentage change needs a defined nonzero baseline;
  rate changes are expressed in percentage points (37.5% versus 86.4% is
  −48.9 pp).

Missing numeric values, rates without an eligible denominator, and
comparisons without a baseline (including any 2015 selection) display N/A
rather than zero.

## 6. Visuals and interactions

Three pages share the dark motorsport theme with restrained red accents and
English labels: **Overview** (participation, comparison, sprint section,
full-season standings), **Yearly Comparisons** (ten-season trends and the
selected-year comparison with race/sprint counts as context), and **Race
Details** (result-row drill-through from driver, Team, season, or race
contexts). Season, driver, Team, and circuit slicers are visible on the
pages, active selections are shown in context cards, back navigation returns
from Race Details, and reset bookmarks restore the documented defaults,
including the 2024 versus 2023 comparison.

## 7. Validation and limitations

Independent Python checks (`powerbi/validate_*.py`) establish every source
expectation quoted above, and the Desktop walkthrough checklist validates the
refreshed report's counts, filters, drill-through, navigation, and reset
behavior; the two kinds of evidence are kept separate. Limitations: the
study covers only the supplied snapshot; dataset provenance is unverified;
championship and result-point differences are reported, not explained;
participation-based rates do not adjust for differing race calendars.
