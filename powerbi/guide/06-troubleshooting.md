# Troubleshooting

Problems that are easy to hit while building this specific report, and the
fixes.

## Data and refresh

| Symptom | Cause | Fix |
| --- | --- | --- |
| "We couldn't find the file" or `pDataFolder` error on refresh | Parameter missing or pointing at the wrong folder | Recreate `pDataFolder` as a text parameter in Power Query; set the absolute path to the copied `data/raw` (e.g. `C:\Power-BI-Dash\data\raw`). |
| Decimal points fail to load / errors on `points` | Windows locale using a comma decimal separator | Add `Culture = "en-US"` to the `Csv.Document` options in `00_fxLoadCsv.pq` and refresh. |
| `DimDriver` / `DimConstructor` contains far more rows than expected | The in-scope filter references a fact that has not loaded yet | Create queries in the order in the build guide: `fxLoadCsv`, `DimRace`, `DimDriver`, `DimConstructor`, `DimCircuit`, `DimStatus`, `FactGrandPrixEntries`, `FactSprintResults`, `DimSeason`, standings facts, `YearComparison`. |
| `DimSeason` is empty or errors | Created before `DimRace` | Create/reorder `DimRace` first; `DimSeason` references it. |
| Row counts differ from the build guide | Wrong path, stale refresh, or a query edited | Compare with the expected counts table in `01-build-guide.md`; use **Refresh all**; re-paste the query from the repo. |

## Model and filtering

| Symptom | Cause | Fix |
| --- | --- | --- |
| Standings change when a race or circuit is selected | A standings fact is related to `DimRace` by `raceId` | Delete that relationship. The standings facts connect only to `DimSeason`, `DimDriver`, and `DimConstructor`. |
| Season slicer does not affect standings | Slicer is on `DimRace[year]` | Put the season slicer on `DimSeason[year]`. |
| Season slicer does not affect race results | `DimSeason` has no relationship to `DimRace` | Create `DimSeason[year]` → `DimRace[year]`, one-to-many, single direction. |
| Selecting a Team changes a driver's championship points | A driver standings fact includes constructor context | Keep `FactDriverSeasonStandings` keyed by season + driver only; relate it to `DimDriver`, not `DimConstructor`. |
| Counts double when filtering by team or driver | Two active paths between the same tables | Ensure a single star schema: `DimDriver`, `DimConstructor`, `DimRace`, `DimStatus`, `DimCircuit` → facts; no extra fact-to-fact relationships. |
| `YearComparison` filters everything unexpectedly | The selector was related to another table | Remove every relationship involving `YearComparison`. It must stay disconnected. |
| Relationship warning "many-side key not unique" | A dimension query is not deduplicated | Re-check the queries; `DimSeason`, `DimDriver`, `DimConstructor`, `DimCircuit`, `DimStatus` and the standings facts must be unique on their keys. |

## Measures and formatting

| Symptom | Cause | Fix |
| --- | --- | --- |
| A measure errors with "cannot find measure" | It was created under a different name or table, or only part of the block was pasted | Create measures with the exact names from the DAX files; measures reference each other by name. |
| Rates show `1` / `0.375` instead of percentages | Percent format not applied | Measure tools > Format > Percentage, 1 decimal. |
| Percentage-point change shows `0.05` or `5 %` | Wrong format or an extra ×100 | The `(pp)` measure already multiplies by 100; set custom format `+0.0 "pp";-0.0 "pp";0.0 "pp"`. |
| A rate shows blank where N/A is expected | The measure is numeric-only (draft) or the visual suppresses text | Use the provided measures exactly; place rate measures in cards/matrices, where `"N/A"` is displayed as text. |
| Charts break or show empty axis when using a rate | Rate measures can return text `"N/A"` | Chart only rates that exist for the filter context, or use a matrix/table for rate comparisons. The provided layout uses matrices for rates. |
| Totals appear on a matrix and distort the rates | Matrix total row enabled | Format visual > Totals > Off for rate matrices. |
| A visual sums a raw `points` column | Implicit aggregation | Remove it and use `Grand Prix Result Points` / `Sprint Result Points` / championship measures. |
| `Grand Prix Win Count` inflated | Filtering on `positionText` instead of `position`, or using `positionOrder` | Use the provided measure (classified position = 1). |

## Interactions

| Symptom | Cause | Fix |
| --- | --- | --- |
| Drill-through is greyed out | The page has no drill-through fields, or the context has no matching value | On Race Details, add `DimDriver[driverId]`, `DimConstructor[constructorId]`, `DimSeason[year]`, `DimRace[raceId]` to the page's Drill through well. |
| Drill-through arrives with extra filters | Keep-all-filters behaviour | In the Drill through well, choose **Keep all filters** only when intended; otherwise remove unrelated page filters. |
| Back button does nothing | No originating page context | Back works only after a drill-through or page navigation; test from Overview/Yearly Comparisons. |
| Page navigator buttons missing on one page | Navigator inserted on a single page | Copy the buttons to every page or insert the navigator again. |
| Reset button does not restore slicers | Bookmark created without the Data option | Edit the bookmark and tick **Data**; recreate the bookmark after setting the desired slicers. |
| Reset restores 2024 but a slicer stays filtered | Slicer is on another page or not captured by the bookmark | Use View > Bookmarks > **Update**, tick Data, and apply the bookmark to the correct page. |
| Slicer on Yearly Comparisons filters the trend charts unexpectedly | The trend charts are meant to use the full study | Do not filter the trend charts by the comparator; the selector is disconnected, so it only affects the comparison measures. |

## Theme and appearance

| Symptom | Cause | Fix |
| --- | --- | --- |
| Theme not applied | Wrong file selected or theme reset | View > Themes > Browse for themes > `theme/F1DarkMotorsport.json`. |
| Some visuals keep a white background | Visual background overridden manually | Format visual > General > Effects > Background > reset to theme, or set `#22222C` manually. |
| Text unreadable on dark background | Chart text colors inherited from defaults | Set text/labels to `#F2F2F2` and secondary text to `#B8B8C0`. |
| Too much red, charts look alarming | Palette applied to all series | Use gray `#9AA0A6` for series; red only for the highlighted item and header line. |
| Layout looks messy after resizing | Snapping and mixed sizes | Use Format > Align/Distribute, consistent 620/628/644 widths, and the coordinates in `03-page-designs.md`. |

## Sanity checks before declaring it done

1. `python powerbi/validate_final.py` passes.
2. The refreshed report shows every number in the final expected-output list.
3. `powerbi/desktop-checklist.md` is fully ticked with observed values.
4. The `.pbix` refreshes after the repository folder is moved (test the
   parameter path).
