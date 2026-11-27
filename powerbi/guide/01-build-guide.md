# Build guide: from CSV files to the finished report

Follow the steps in order. Everything here is done in Power BI Desktop on
Windows; no Python is required to build the report.

Estimated time for the first build: 2–3 hours. Saves the file as
`Formula1Dashboard.pbix` when done.

## 0. Prepare

1. Copy the whole repository (including `data/raw/`) to the Windows machine,
   for example to `C:\Power-BI-Dash`.
2. Open Power BI Desktop > **Blank report**.
3. Optional but recommended: run `python powerbi/validate_final.py` in the
   repository first. It prints the expected numbers; every later check in
   this guide compares against them.

## 1. Create the folder parameter

1. **Home > Transform data** to open Power Query.
2. **Home > Manage Parameters > New Parameter**:
   - Name: `pDataFolder`
   - Type: **Text**
   - Current Value: the absolute path to the copied `data/raw` folder, for
     example `C:\Power-BI-Dash\data\raw` (no trailing backslash needed).
3. Click **OK**.

`parameters/SourceFolder.pq` contains the same parameter as a reference.

## 2. Create the queries

All queries are pasted into the Advanced Editor. For each file below:
**Home > New Source > Blank Query > Home > Advanced Editor**, replace the
contents with the file text, click **Done**, then rename the query in the
**Queries** pane.

Create them in this order — later queries reference earlier ones:

| Order | Query name | File | Notes |
| --- | --- | --- | --- |
| 1 | `fxLoadCsv` | `queries/00_fxLoadCsv.pq` | Shared loader function. It reads `pDataFolder` and converts `\N`/empty to null. |
| 2 | `DimRace` | `queries/DimRace.pq` | Scopes the calendar to 2015–2024. |
| 3 | `DimDriver` | `queries/DimDriver.pq` | Uses the in-scope fact to keep only study drivers. |
| 4 | `DimConstructor` | `queries/DimConstructor.pq` | Renames `name` to `Team` for display. |
| 5 | `DimCircuit` | `queries/DimCircuit.pq` | Circuits used by the in-scope races. |
| 6 | `DimStatus` | `queries/DimStatus.pq` | Finishing-status lookup (Accident, Disqualified, …). |
| 7 | `FactGrandPrixEntries` | `queries/FactGrandPrixEntries.pq` | One row per recorded driver/race result. |
| 8 | `FactSprintResults` | `queries/FactSprintResults.pq` | One row per sprint result. |
| 9 | `DimSeason` | `queries/DimSeason.pq` | References `DimRace`; one row per season. |
| 10 | `FactDriverSeasonStandings` | `queries/FactDriverSeasonStandings.pq` | Final-round snapshot only. |
| 11 | `FactConstructorSeasonStandings` | `queries/FactConstructorSeasonStandings.pq` | Final-round snapshot only. |
| 12 | `YearComparison` | `queries/YearComparison.pq` | Disconnected year selector; no relationship anywhere. |

**Close & Apply.**

## 3. Check the data

In the Data view, confirm the row counts before building visuals:

| Table | Expected rows |
| --- | --- |
| `DimSeason` | 10 |
| `DimRace` | 209 |
| `DimDriver` | 53 |
| `DimConstructor` | 18 |
| `DimCircuit` | 32 |
| `FactGrandPrixEntries` | 4,219 |
| `FactSprintResults` | 360 |
| `FactDriverSeasonStandings` | 223 |
| `FactConstructorSeasonStandings` | 101 |
| `YearComparison` | 10 |

If a count is wrong, check the `pDataFolder` path and the loader query before
going further.

Also add one calculated column to `DimDriver` for readable names (Modeling >
New Column):

```DAX
Driver = DimDriver[forename] & " " & DimDriver[surname]
```

## 4. Build the relationships

Open **Model view**. Create these relationships (drag the dimension key onto
the fact key), all **single direction** (dimension filters the fact), with
the stated cardinality:

| From (one side) | To (many side) | Cardinality |
| --- | --- | --- |
| `DimRace[raceId]` | `FactGrandPrixEntries[raceId]` | One-to-many |
| `DimDriver[driverId]` | `FactGrandPrixEntries[driverId]` | One-to-many |
| `DimConstructor[constructorId]` | `FactGrandPrixEntries[constructorId]` | One-to-many |
| `DimStatus[statusId]` | `FactGrandPrixEntries[statusId]` | One-to-many |
| `DimCircuit[circuitId]` | `DimRace[circuitId]` | One-to-many |
| `DimRace[raceId]` | `FactSprintResults[raceId]` | One-to-many |
| `DimDriver[driverId]` | `FactSprintResults[driverId]` | One-to-many |
| `DimConstructor[constructorId]` | `FactSprintResults[constructorId]` | One-to-many |
| `DimStatus[statusId]` | `FactSprintResults[statusId]` | One-to-many |
| `DimSeason[year]` | `DimRace[year]` | One-to-many |
| `DimSeason[year]` | `FactDriverSeasonStandings[year]` | One-to-many |
| `DimSeason[year]` | `FactConstructorSeasonStandings[year]` | One-to-many |
| `DimDriver[driverId]` | `FactDriverSeasonStandings[driverId]` | One-to-many |
| `DimConstructor[constructorId]` | `FactConstructorSeasonStandings[constructorId]` | One-to-many |

Rules that prevent wrong numbers:

- **Never** relate the standings facts to `DimRace` by `raceId`. If you do,
  selecting one race shows only that round's cumulative snapshot instead of
  the full season.
- **Never** relate `DimDriver` to `DimConstructor`.
- **Never** create a relationship for `YearComparison`.
- If Power BI warns that a many-side key is not unique, the query is wrong;
  re-check the row counts above.

Optional cleanup for a friendlier field list: in Model view, hide the key
columns (`raceId`, `driverId`, `constructorId`, `circuitId`, `statusId`,
`year` where it is only a join key) from **Report view** by right-clicking >
**Hide in report view**.

## 5. Create the measures

For every measure in the five DAX files:

1. **Home > New Measure** (or right-click the fact table > New measure).
2. Paste the measure **name and definition** exactly as written, including
   line breaks.
3. Set the format in **Measure tools** using the table below.
4. Measures are stored in the table that is selected when you create them;
   name them exactly as in the files because other measures reference them.

| Measures | Format |
| --- | --- |
| Race/entry/win/podium/appearance counts | Whole number |
| Result points, championship points | Decimal, 1 place (`#,##0.0`) |
| Rates (`Driver Win Rate`, `Team Win Rate`, …) | Percentage, 1 decimal |
| Change in totals (`… Change %`) | Percentage, 1 decimal, custom `+0.0 %;-0.0 %;0.0 %` |
| Change in rates (`… Change (pp)`) | Custom `+0.0 "pp";-0.0 "pp";0.0 "pp"` (the measure already multiplies by 100) |
| Positions | Whole number |
| `… Display` measures | Text |
| `… Note`, `… Context`, `… Definition Note` | Text |

The files are grouped so you can paste sequentially:
`Overview.dax` → `Comparison.dax` → `Sprint.dax` → `Standings.dax` →
`YearlyComparisons.dax` → `RaceDetails.dax`. The full list with plain-English
descriptions is in `02-metrics-reference.md`.

**Important:** rate and change measures can return the text `"N/A"`. Use them
in cards, matrices, and tables — not as numeric chart values, where text
cannot be plotted.

## 6. Apply the theme and canvas

1. **View > Themes > Browse for themes** and pick
   `powerbi/theme/F1DarkMotorsport.json`.
2. Select the page background (click empty canvas) > **Format page > Canvas
   settings > Custom**, set **1600 × 900**.
3. Set the page background to `#14141B` if the theme did not apply it.
4. Turn off **Snap to grid** while placing visuals, then use **Align** and
   **Distribute** commands to line things up. Turn snapping back on for fine
   adjustments.

The visual layout, sizes, and text-box copy are in `03-page-designs.md`.

## 7. Build the three pages

Follow `03-page-designs.md` visual by visual. Rename the pages **Overview**,
**Yearly Comparisons**, and **Race Details** (right-click the page tab >
Rename page).

## 8. Wire the interactions

### Slicers

- Overview: `DimSeason[year]` (dropdown), `DimDriver[Driver]` (dropdown),
  `DimConstructor[Team]` (dropdown), `DimCircuit[name]` (dropdown).
- Yearly Comparisons: `YearComparison[year]` (dropdown, **single select**),
  with the default selection **2024**; plus `DimDriver[Driver]` and
  `DimConstructor[Team]` dropdowns so result comparisons can be narrowed
  without changing the comparator. A circuit slicer is optional here.
- Do **not** add another **year** slicer to Yearly Comparisons.

### Navigation

**Insert > Buttons > Navigator > Page navigator** inserts buttons for all
three pages. Place them in the header and restyle them: dark fill
`#22222C`, white text, red accent on hover/selected.

### Drill-through

On **Race Details**, drag these fields into the **Drill through** well of the
page (Visualizations pane > Drill through):

- `DimDriver[driverId]`
- `DimConstructor[constructorId]`
- `DimSeason[year]`
- `DimRace[raceId]`

Add **Insert > Buttons > Back** so a drill-through can return to the
originating page. On the source visuals (Overview and Yearly Comparisons),
right-click a data point > Drill through to check it works.

### Reset controls

1. Set every slicer to the documented default (Yearly Comparisons = 2024).
2. **View > Bookmarks > Add** and name it **Reset Overview** (or
   **Reset Yearly Comparisons**).
3. Clear the slicers, add a second bookmark named **Cleared state**.
4. Add a button **Insert > Buttons > Blank**, label it **Reset filters**, and
   set **Action > Type > Bookmark** to the reset bookmark.
5. In the bookmark pane, tick **Data** for the reset bookmark so it restores
   slicer selections (not just visibility).

## 9. Save and test

1. Save as `Formula1Dashboard.pbix`.
2. **Home > Refresh**. Everything must refresh without errors.
3. Walk through `powerbi/desktop-checklist.md` and record the observed
   numbers next to each expectation.
4. Run `python powerbi/validate_final.py` and compare its printed values with
   the refreshed report.

## 10. Pre-presentation checklist

- [ ] All three pages use the dark theme, white text, red accents only for
      emphasis.
- [ ] Every page has a plain-language subtitle that a non-F1 viewer
      understands.
- [ ] No visual uses a raw numeric column with automatic aggregation.
- [ ] Season filtering goes through `DimSeason[year]`.
- [ ] Standings do not change when a race or circuit is selected.
- [ ] Selecting a Team does not change a driver's championship points.
- [ ] Rates show a driver or Team name next to the value.
- [ ] N/A appears where a value is undefined (2015 comparison, missing
      prior-year participation, zero baseline, no eligible rate denominator).
- [ ] Drill-through, Back, page navigation, and Reset filters all work.
- [ ] The file refreshes from the copied `data/raw` folder after relocation.
