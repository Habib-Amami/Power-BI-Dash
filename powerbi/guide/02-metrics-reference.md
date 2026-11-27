# Metrics reference

Every measure in the report, described three ways:

- **Plain English** — what to say to someone who does not know Formula 1.
- **Exact definition** — how it is calculated (the DAX files are the source
  of truth).
- **Example** — a value verified against the CSVs and printed by
  `validate_final.py`.

61 measures exist across six files. Measures that return text (`N/A`,
notes, context) belong in cards and tables, not in charts.

## The F1 words used in metric names

A one-line reminder (full primer in `04-f1-primer.md`):

- **Grand Prix** — the main race of a weekend; a season has many of them.
- **Sprint** — a separate, shorter race at some weekends; a different event
  type with its own results.
- **Driver** — the person racing the car.
- **Constructor / Team** — the team that builds and runs the cars; each team
  normally fields two drivers. The report displays this as **Team**.
- **Podium** — a finish in the top three.
- **Entry** — a recorded driver participation in a race, including
  retirements and disqualifications.
- **Result points** — points scored in an individual race.
- **Championship points** — the official season total in the standings.

## 1. Participation and results (`Overview.dax`, `Comparison.dax`)

| Measure | Plain English | Exact definition | Example |
| --- | --- | --- | --- |
| `Grand Prix Race Count` | How many races are in view. | Distinct `raceId` in the Grand Prix fact. | 209 for 2015–2024; 24 for 2024. |
| `Grand Prix Entry Count` | How many driver-race participations are in view. | Row count of `FactGrandPrixEntries` (one row per recorded driver/race result, including DNF/DSQ). | 4,219 total; 479 in 2024. |
| `Grand Prix Win Count` | How many races were won. | Entries with classified position 1. | 209 total; 24 in 2024. |
| `Grand Prix Podium Finish Count` | How many top-three finishes. | Entries with classified position 1–3 (missing positions excluded). | 627 total; 72 in 2024. |
| `Grand Prix Result Points` | Points scored in Grand Prix races, adding nothing from sprints or championships. | Sum of `points` in the Grand Prix fact; fractional values kept. | 21,171.5 total; 2,443 in 2024. |
| `Driver Win Rate` | Of the races a driver entered, what share did they win? | Driver wins ÷ that driver's entries. N/A without entries. | Verstappen 2024: 9 ÷ 24 = 37.5%. |
| `Driver Podium Rate` | Of the races a driver entered, what share ended on the podium? | Driver podium finishes ÷ that driver's entries. N/A without entries. | Verstappen 2024: 14 ÷ 24 = 58.3%. |
| `Team Race Appearance Count` | How many races a team took part in — counted once per race, not once per driver. | Distinct `raceId` in the team's entries. | Red Bull 2024: 24 appearances from 48 driver entries. |
| `Team Win Rate` | Of the races a team entered, what share did it win? | Team wins ÷ team race appearances. | Red Bull 2024: 9 ÷ 24 = 37.5%. |
| `Team Podium Race Count` | How many races produced at least one podium for the team. | Distinct races with ≥1 team podium finish. | Red Bull 2024: 14 races (with 18 podium finishes). |
| `Team Podium-Race Rate` | Of the races a team entered, how many had a podium? | Team podium races ÷ team race appearances. | Red Bull 2024: 14 ÷ 24 = 58.3%. |
| `Comparison Definition Note` | A sentence you can place on the page explaining the denominators. | Static text. | — |
| `Overview Selection Context` | The active filters written in words. | Text of selected season, driver, Team, circuit (or All/Multiple). | "Season: 2024 \| Driver: All \| Team: All \| Circuit: All". |

Teaching point: Red Bull's 2024 season is the clean demonstration. 48 driver
entries, but only 24 races, so team rates use 24. The two drivers produced 18
podium finishes across 14 races, so the podium-race rate counts 14 — not 18.
At the 2015 Abu Dhabi Grand Prix, Mercedes had two podium finishes but one
team podium race.

## 2. Sprint (`Sprint.dax`)

Sprint coverage in the supplied data is **2021–2024 only**; before that the
report shows a note, not zeros.

| Measure | Plain English | Exact definition | Example |
| --- | --- | --- | --- |
| `Sprint Race Count` | How many sprint races are in view. | Distinct `raceId` in the sprint fact. | 18 total; 6 in 2024. |
| `Sprint Entry Count` | How many sprint participations. | Row count of `FactSprintResults`. | 360 total; 120 in 2024. |
| `Sprint Result Points` | Sprint points, kept separate from Grand Prix points. | Sum of sprint `points`. | 558 total; 216 in 2024. |
| `Sprint Win Count` | Sprint wins. | Sprint entries in position 1. | 18 total; 6 in 2024. |
| `Sprint Podium Finish Count` | Sprint top-three finishes. | Sprint entries in positions 1–3. | 54 total; 18 in 2024. |
| `Sprint Availability Note` | Explains when no sprint data exists. | Returns an availability sentence or a no-sprint-results sentence. | 2019 → "No sprint results recorded…". |
| `Sprint Definition Note` | Explains that sprint results never affect Grand Prix totals. | Static text. | — |

Teaching point: a sprint win is not a Grand Prix win. In 2024 there were
6 sprint wins and 24 Grand Prix wins; adding them would be wrong.

## 3. Season-end standings (`Standings.dax`)

| Measure | Plain English | Exact definition | Example |
| --- | --- | --- | --- |
| `Driver Championship Points` | The driver's official points total at season end. | Sum over the terminal standings snapshot rows in context (one per season). | Verstappen 2024: 437; 2023: 575. |
| `Driver Championship Position` | The driver's official season ranking. | Position from the terminal snapshot. | Verstappen 2024: 1. |
| `Constructor Championship Points` | The team's official points total at season end. | Sum over the terminal constructor snapshot rows in context. | McLaren 2024: 666; Red Bull 2023: 860. |
| `Constructor Championship Position` | The team's official season ranking. | Position from the terminal snapshot. | McLaren 2024: 1. |
| `Standings Definition Note` | Explains full-season scope and that championship points are not result-point sums. | Static text. | — |

Teaching point: championship points are not rebuilt from race results.
The supplied data has two constructor differences that the report keeps
rather than "fixing": Force India 2018 shows 52 championship points while its
recorded race results sum to 111; Racing Point 2020 shows 195 versus 210.
The report states the difference; it does not invent an explanation.

Filter rule: standings answer to the **season** and the **driver/Team**. A
race or circuit selection must not change them — that is why the standings
facts hang off `DimSeason`, not `DimRace`.

## 4. Yearly comparison (`YearlyComparisons.dax`)

### Helpers

| Measure | Plain English | Exact definition |
| --- | --- | --- |
| `Selected Season` | The one season chosen on the Yearly Comparisons page. | The single value of the disconnected `YearComparison[year]` selector. |
| `Previous Year` | The calendar year immediately before it, inside 2015–2024. | `Selected Season - 1`, blank when that would be before 2015. |
| `Comparison Selection Note` | A sentence naming the two years being compared. | Text; explains the 2015 N/A boundary. |

### Selected / previous pairs

Each "Selected Season …" measure is the base metric evaluated for the
chosen season; the "Previous Year …" measure is the same metric evaluated for
the year before. The previous side returns **N/A** when the competitor has no
participation in that season — it is not shown as zero.

| Selected season measure | Previous-year counterpart | What it compares |
| --- | --- | --- |
| `Selected Season Grand Prix Race Count` | `Previous Year Grand Prix Race Count` | Race exposure. |
| `Selected Season Sprint Race Count` | `Previous Year Sprint Race Count` | Sprint exposure (0 before 2021). |
| `Selected Season Grand Prix Result Points` | `Previous Year Grand Prix Result Points` | Grand Prix points. |
| `Selected Season Sprint Result Points` | `Previous Year Sprint Result Points` | Sprint points (N/A when no sprints). |
| `Selected Season Driver Championship Points` | `Previous Year Driver Championship Points` | Full-season driver total. |
| `Selected Season Constructor Championship Points` | `Previous Year Constructor Championship Points` | Full-season team total. |
| `Selected Season Driver Win Rate` | `Previous Year Driver Win Rate` | Driver win rate. |
| `Selected Season Driver Podium Rate` | `Previous Year Driver Podium Rate` | Driver podium rate. |
| `Selected Season Team Win Rate` | `Previous Year Team Win Rate` | Team win rate (appearance denominator). |
| `Selected Season Team Podium-Race Rate` | `Previous Year Team Podium-Race Rate` | Team podium-race rate. |

### Changes

| Measure | Plain English | Exact definition | Example |
| --- | --- | --- | --- |
| `Grand Prix Result Points Change %` | How much Grand Prix points grew or shrank. | (selected − previous) ÷ previous. N/A when previous is missing or zero. | 2024 vs 2023: (2,443 − 2,242) ÷ 2,242 ≈ +9.0%. |
| `Sprint Result Points Change %` | Sprint points change. | Same rule. | 2024 vs 2023: 216 vs 216 → 0.0%. |
| `Driver Championship Points Change %` | Year-over-year championship change. | Same rule. | Verstappen: (437 − 575) ÷ 575 ≈ −24.0%. |
| `Constructor Championship Points Change %` | Team championship change. | Same rule. | Use the selected team's context. |
| `Driver Win Rate Change (pp)` | Change in win rate, in **percentage points**. | (selected rate − previous rate) × 100. N/A if either side is unavailable. | Verstappen: 37.5% vs 86.4% → −48.9 pp. |
| `Driver Podium Rate Change (pp)` | Change in podium rate. | Same rule. | Verstappen: 58.3% vs 95.5% → −37.1 pp. |
| `Team Win Rate Change (pp)` | Change in team win rate. | Same rule. | Red Bull: 37.5% vs 95.5% → −58.0 pp. |
| `Team Podium-Race Rate Change (pp)` | Change in team podium-race rate. | Same rule. | Red Bull: 58.3% vs 95.5% → −37.1 pp. |

Teaching point: **percent change and percentage points are different.** A win
rate moving from 25% to 30% is a 5-percentage-point increase, not a 5%
increase (the relative increase would be 20%). The `(pp)` measures are
already multiplied by 100, so format them with the `"pp"` suffix and do not
apply a percent format.

Examples of N/A that are intentional:

- Any 2015 selection: there is no 2014 season in the study.
- Bearman in 2024: he had no 2023 entries, so his previous side is N/A.
- Russell 2020 vs 2019: his 2019 result points were 0, so the percentage
  change is N/A while the previous value itself is displayed as 0.
- A rate for a selection with no entries.

## 5. Race Details (`RaceDetails.dax`)

| Measure | Plain English | Exact definition |
| --- | --- | --- |
| `Grand Prix Finishing Position Display` | The finishing position, or N/A when the driver did not finish. | Row-level position; N/A when blank. |
| `Grand Prix Result Points Display` | Points for that Grand Prix row. | Row-level points; N/A when blank. |
| `Sprint Finishing Position Display` | The sprint finishing position, or N/A. | Row-level sprint position; N/A when blank. |
| `Sprint Result Points Display` | Points for that sprint row. | Row-level sprint points; N/A when blank. |
| `Race Details Definition Note` | Explains that status and the record remain when a number is missing. | Static text. |

Teaching point: 641 Grand Prix entries have no classified position (they
retired, were disqualified, withdrew, or were not classified) but they keep
their recorded status — Accident, Collision, Disqualified, and so on — and
stay in the entry count. That is why "entries" is not the same as "starts".

## Formatting summary

| Kind | Format | Example display |
| --- | --- | --- |
| Counts | Whole number | 4,219 |
| Points | Decimal, 1 place | 2,443.0 |
| Rates | Percentage, 1 decimal | 37.5% |
| Percent change | Percentage, 1 decimal, signed | +9.0% |
| Percentage-point change | Custom `+0.0 "pp";-0.0 "pp";0.0 "pp"` | −48.9 pp |
| Positions | Whole number | 1 |
| Display/notes | Text | N/A |

## Numbers the finished report must show

Run `python powerbi/validate_final.py` and compare with the refreshed report:

| Check | Expected |
| --- | --- |
| Unfiltered races / entries | 209 / 4,219 |
| 2024 races / entries | 24 / 479 |
| 2024 wins / podium finishes | 24 / 72 |
| Sprint races / rows (2015–2024) | 18 / 360 |
| 2024 sprint wins / podiums / points | 6 / 18 / 216 |
| Grand Prix result points total | 21,171.5 |
| Terminal standings rows | 223 drivers / 101 constructors |
| Verstappen 2024 / 2023 championship | 437 / 575 |
| McLaren 2024 championship | 666 |
| Force India 2018 | 52 championship vs 111 result points |
| Racing Point 2020 | 195 championship vs 210 result points |
| Default yearly comparison | 2024 vs 2023, 2,443 vs 2,242 |
