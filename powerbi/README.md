# Power BI report code

This directory holds the code artifacts for the Formula 1 dashboard
tickets ([#9](https://github.com/Habib-Amami/Power-BI-Dash/issues/9) onward):

- `parameters/SourceFolder.pq` defines the configurable source-folder parameter.
- `queries/` contains the shared CSV loader and import queries.
- `measures/Overview.dax` contains the participation measures.
- `measures/Comparison.dax` contains the driver and team comparison measures
  (ticket #10): wins, podium finishes, result points, and the rate measures
  with entry- and appearance-based denominators.
- `measures/Sprint.dax` contains the sprint measures (ticket #11), kept
  separate from the Grand Prix outcomes.
- `measures/Standings.dax` contains the season-end championship measures
  (ticket #12), sourced from terminal standings snapshots only.
- `measures/YearlyComparisons.dax` contains the yearly comparison measures
  (ticket #13), driven by the disconnected `YearComparison` selector.
- `measures/RaceDetails.dax` contains the result-row display measures
  (ticket #14) that show missing numerics as N/A in drill-through tables.
- `theme/F1DarkMotorsport.json` is the report theme: dark styling with
  restrained red accents.
- `guide/` is the full visual build guide: step-by-step build, every metric
  described in plain English, page-by-page layouts, an F1 primer for
  non-experts, a demo script, and troubleshooting. Start at
  `guide/README.md`.
- `desktop-checklist.md` is the manual Power BI Desktop walkthrough for the
  interaction checks (filtering, drill-through, navigation, reset).
- `submission.md` describes the final packaging (ticket #15) and
  `submission/report.md` is the explanatory report for the submission.
- `validate_overview.py`, `validate_comparison.py`, `validate_sprint.py`,
  `validate_standings.py`, `validate_yearly.py`, and `validate_details.py`
  check the source expectations independently of Power BI.
  `validate_final.py` runs all of them and prints the consolidated expected
  report outputs.

## Importing into Power BI Desktop

1. Copy the repository to the Windows machine that will host the report.
2. In Power Query, create a text parameter named `pDataFolder` and set it to the
   absolute path of the copied `data/raw` directory.
3. Create the `fxLoadCsv` function from `queries/00_fxLoadCsv.pq`.
4. Create the queries in `queries/DimRace.pq`, `DimDriver.pq`,
   `DimConstructor.pq`, `DimCircuit.pq`, `DimStatus.pq`,
   `FactGrandPrixEntries.pq`, `FactSprintResults.pq`, `DimSeason.pq`,
   `FactDriverSeasonStandings.pq`, `FactConstructorSeasonStandings.pq`, and
   `YearComparison.pq` (DimSeason depends on DimRace, so create them in that
   order; YearComparison stays disconnected from every other table).
5. Apply the relationships in `model.md` and put the season slicer on
   `DimSeason[year]`.
6. Create the measures in `measures/Overview.dax`, `measures/Comparison.dax`,
   `measures/Sprint.dax`, `measures/Standings.dax`,
   `measures/YearlyComparisons.dax`, and `measures/RaceDetails.dax`, and
   format the four rate measures as percentages with one decimal.
7. Import `theme/F1DarkMotorsport.json` as the report theme.

The raw CSV files are not modified. Refreshing the report reads the files from
the single `pDataFolder` parameter.

## Local validation

From the repository root:

```text
python powerbi/validate_final.py
```

This runs every validator and prints the expected report outputs. The
individual scripts (`validate_overview.py`, `validate_comparison.py`,
`validate_sprint.py`, `validate_standings.py`, `validate_yearly.py`,
`validate_details.py`) can also be run on their own.

Power BI Desktop validation is still required on Windows: follow
`powerbi/desktop-checklist.md` for the interaction walkthrough (filtering,
drill-through, navigation, reset) and record the observed outputs. Use
`powerbi/submission.md` for the final packaging. The
comparison measures must show 24 Grand Prix wins and
72 podium finishes for 2024 across the full field, and the sprint measures
must show 6 sprint wins and 18 sprint podium finishes for 2024; rates for a
selection without entries display N/A. The standings section must show the
season-end values in `model.md`, and race/circuit selections must not change
them. The Yearly Comparisons page opens at 2024 versus 2023 and reproduces
the scenario outputs listed in `model.md`.
