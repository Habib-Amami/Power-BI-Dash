# Submission packaging

Follow these steps once the report is built and validated (see
`powerbi/README.md` for the build and `powerbi/desktop-checklist.md` for the
Desktop walkthrough).

## Package contents

1. `Formula1Dashboard.pbix` — the completed report saved in Power BI Desktop.
2. `data/raw/` — the supplied CSV snapshot, unmodified.
3. `powerbi/README.md` and `powerbi/parameters/SourceFolder.pq` — refresh
   instructions for relocation.
4. `powerbi/submission/report.md` — the English explanatory report, at most
   five pages.

Keep the `.pbix` out of git; it is a local, regenerated artifact.

## Refresh from the packaged data

1. After relocating the package, open `Formula1Dashboard.pbix` in Power BI
   Desktop.
2. Set the `pDataFolder` text parameter to the absolute path of the packaged
   `data/raw` folder.
3. Refresh all tables. No CSV in `data/raw/` is modified by a refresh.

## Final validation boundary

- Automated checks: run `python powerbi/validate_final.py`; every validator
  must pass and the printed outputs are what the refreshed report must show.
- Desktop walkthrough: complete every item in `powerbi/desktop-checklist.md`
  and record the observed outputs as evidence.
- Unresolved failures are fixed before the package is called complete.

## Source attribution

The report describes its input as the supplied local Formula 1 CSV snapshot
in `data/raw/`. The original download source and license are unverified; do
not invent provenance. Include an original source link only if a verified one
becomes available. Wikipedia links inside the dimension records do not
establish dataset provenance.

## Scope reminder

The submitted scope stays the agreed 2015–2024 descriptive study: no
forecasts, no lap-by-lap pace or pit-stop speed analysis, and no merged team
lineages.
