# Report model

Mermaid diagrams of the model and its preparation lineage are in
`guide/07-data-diagram.md`.

Load the following tables and mark `FactGrandPrixEntries` as the fact table:

| From | Column | To | Column | Cardinality |
| --- | --- | --- | --- | --- |
| `DimRace` | `raceId` | `FactGrandPrixEntries` | `raceId` | One-to-many |
| `DimDriver` | `driverId` | `FactGrandPrixEntries` | `driverId` | One-to-many |
| `DimConstructor` | `constructorId` | `FactGrandPrixEntries` | `constructorId` | One-to-many |
| `DimCircuit` | `circuitId` | `DimRace` | `circuitId` | One-to-many |
| `DimStatus` | `statusId` | `FactGrandPrixEntries` | `statusId` | One-to-many |
| `DimRace` | `raceId` | `FactSprintResults` | `raceId` | One-to-many |
| `DimDriver` | `driverId` | `FactSprintResults` | `driverId` | One-to-many |
| `DimConstructor` | `constructorId` | `FactSprintResults` | `constructorId` | One-to-many |
| `DimStatus` | `statusId` | `FactSprintResults` | `statusId` | One-to-many |
| `DimSeason` | `year` | `DimRace` | `year` | One-to-many |
| `DimSeason` | `year` | `FactDriverSeasonStandings` | `year` | One-to-many |
| `DimSeason` | `year` | `FactConstructorSeasonStandings` | `year` | One-to-many |
| `DimDriver` | `driverId` | `FactDriverSeasonStandings` | `driverId` | One-to-many |
| `DimConstructor` | `constructorId` | `FactConstructorSeasonStandings` | `constructorId` | One-to-many |

Use single-direction filtering from dimensions to facts. Do not relate
`DimDriver` directly to `DimConstructor`; a result row connects them through
`FactGrandPrixEntries`.

The season slicer must use `DimSeason[year]`, not `DimRace[year]`. That is
what keeps the season filter shared with race results while race and circuit
selections stay on the `DimRace` side and cannot flow into the season-end
standings facts. Do not relate the standings facts to `DimRace` by `raceId`:
a race or circuit selection must never reattribute full-season championship
points.

## Expected checks

- `Grand Prix Race Count` returns 209 with no filters and 24 for 2024.
- `Grand Prix Entry Count` returns 4,219 with no filters and 479 for 2024.
- The fact table has one row per recorded driver/race entry in the study.
- No relationship warning reports a many-side key that was expected to be
  unique.

## Comparison measure checks (ticket #10)

- `Grand Prix Win Count` returns 209 with no filters, 24 for 2024.
- `Grand Prix Podium Finish Count` returns 627 with no filters, 72 for 2024.
- `Grand Prix Result Points` returns 21,171.5 with no filters, preserving
  fractional values.
- For Max Verstappen in 2024: `Grand Prix Entry Count` 24, `Grand Prix Win
  Count` 9, `Grand Prix Podium Finish Count` 14, `Grand Prix Result Points`
  399, `Driver Win Rate` 37.5%, `Driver Podium Rate` 58.3%.
- For Red Bull in 2024: `Team Race Appearance Count` 24 (not the 48 entries),
  `Team Win Rate` 37.5%, `Team Podium Race Count` 14, `Team Podium-Race Rate`
  58.3%, `Grand Prix Podium Finish Count` 18.
- For Mercedes in the 2015 Abu Dhabi Grand Prix: `Grand Prix Podium Finish
  Count` 2 but `Team Podium Race Count` 1.
- Rate measures show N/A whenever a selection has no eligible denominator.

## Sprint measure checks (ticket #11)

- `Sprint Race Count` returns 18 with no filters and 6 for 2024.
- `Sprint Entry Count` returns 360 with no filters and 120 for 2024.
- `Sprint Win Count` returns 18 with no filters and 6 for 2024.
- `Sprint Podium Finish Count` returns 54 with no filters and 18 for 2024.
- `Sprint Result Points` returns 558 with no filters and 216 for 2024.
- Season selections for 2015–2020 show the no-sprint-results note, because
  sprint coverage in the snapshot starts in 2021.
- Sprint filtering leaves every Grand Prix participation and rate denominator
  unchanged (209 races, 4,219 entries, and the checks above still hold).

## Standings measure checks (ticket #12)

- `Driver Championship Points` for Verstappen in 2024 is 437, position 1;
  in 2023 it is 575.
- `Constructor Championship Points` for Red Bull in 2023 is 860; for McLaren
  in 2024 it is 666, position 1.
- The standings facts hold one terminal snapshot per season: 223 driver rows
  and 101 constructor rows for 2015–2024, with unique season/competitor keys.
- Force India in 2018 shows `Constructor Championship Points` 52 while summed
  Grand Prix result points are 111; Racing Point in 2020 shows 195 versus 210.
  The report preserves both differences without claiming a cause.
- Driver result points (Grand Prix plus sprint) reconcile with driver
  championship points for all 223 driver seasons.
- Selecting a race or a circuit leaves `Driver Championship Points` and
  `Constructor Championship Points` unchanged; selecting a Team does not
  change `Driver Championship Points`.

## Yearly comparison checks (ticket #13)

- The Yearly Comparisons page slicer uses the disconnected
  `YearComparison[year]` table with default 2024; `YearComparison` has no
  relationships to any other table.
- With the default selection the comparison cards show: Grand Prix result
  points 2,443 versus 2,242; sprint result points 216 versus 216; Grand Prix
  races 24 versus 22; sprint races 6 versus 6.
- For Verstappen: driver championship points 437 versus 575, driver win rate
  37.5% versus 86.4%, so `Driver Win Rate Change (pp)` shows -48.9.
- Selecting 2015 shows N/A previous-year comparisons (`Previous Year` is
  blank).
- Bearman in 2024 versus 2023: the previous-year side is N/A because he has
  no 2023 entries; it is never presented as zero.
- Russell for 2020 versus 2019: previous-year result points display 0 (21
  recorded 2019 entries scored 0.0), and `Grand Prix Result Points Change %`
  is N/A because the baseline is zero.
- Percentage-point changes use a `+0.0 "pp";-0.0 "pp"` format; percentage
  changes display as percentages with one decimal.

## Race Details checks (ticket #14)

- Drill-through tables sit at result-row grain: `FactGrandPrixEntries` for
  Grand Prix records and `FactSprintResults` for sprint records, each
  showing race identity, driver, Team, `DimStatus[status]`, and the display
  measures.
- `Grand Prix Finishing Position Display` shows N/A for the 641 entries with
  a missing classified position while `DimStatus[status]` keeps the recorded
  outcome; the positionText markers behind those rows are R (605), W (25),
  D (10), and E (1).
- 2,013 entries with a missing finishing time remain available as records;
  15 sprint rows with a missing position remain available.
- No display measure deletes a record: missing values are presentation-level
  N/A only.
