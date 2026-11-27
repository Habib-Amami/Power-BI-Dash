# Power BI Desktop walkthrough checklist

Manual validation in Power BI Desktop on Windows. These are the interaction
checks that the Python validators cannot cover. Record actual outputs next to
each expectation and keep the evidence (screenshots or notes) with the
submission for ticket #15.

## Setup

1. Copy the repository (including `data/raw/`) to the Windows machine.
2. Create the `pDataFolder` text parameter pointing at the copied `data/raw`
   folder; create the queries, relationships, and measures exactly as
   `powerbi/README.md` describes.
3. Import `powerbi/theme/F1DarkMotorsport.json` via View > Themes so every
   page uses the dark motorsport theme with restrained red accents.

## Page: Overview

- [ ] The report refreshes; no relationship warnings report a many-side key
      that was expected to be unique.
- [ ] Unfiltered: 209 Grand Prix races and 4,219 entries; 2024 shows 24 races
      and 479 entries (labels say "entries", not "starts").
- [ ] Season slicer on `DimSeason[year]`; selecting 2024 leaves the sprint
      measures at 6 sprint wins and 18 sprint podium finishes.
- [ ] Driver, Team, and circuit slicers update the applicable measures and the
      `Overview Selection Context` card; season context reads from
      `DimSeason[year]`.
- [ ] Comparison measures: 2024 shows 24 wins and 72 podium finishes; Red Bull
      2024 shows `Team Race Appearance Count` 24 (not 48) and Mercedes at the
      2015 Abu Dhabi Grand Prix shows 2 podium finishes but 1 team podium
      race.
- [ ] Standings section labeled Full-season standings: Verstappen 2024 shows
      437 championship points; Force India 2018 shows 52 championship points;
      Racing Point 2020 shows 195. Selecting a race or a circuit does not
      change these values, and selecting a Team does not change a driver's
      championship total.
- [ ] Sprint section: seasons 2015–2020 show the no-sprint-results note.

## Page: Yearly Comparisons

- [ ] Slicer on the disconnected `YearComparison[year]`, default 2024; the
      page opens at 2024 versus 2023.
- [ ] Default cards: Grand Prix result points 2,443 vs 2,242; sprint result
      points 216 vs 216; races 24 vs 22; sprint races 6 vs 6.
- [ ] Verstappen: championship points 437 vs 575; `Driver Win Rate Change
      (pp)` shows -48.9 (37.5% vs 86.4%).
- [ ] Selecting 2015 shows the N/A boundary note and N/A previous-year
      comparisons.
- [ ] Bearman 2024 versus 2023: previous-year side is N/A (no 2023 entries),
      never zero.
- [ ] Russell 2020 versus 2019: previous-year result points display 0, and the
      percentage change is N/A (zero baseline).
- [ ] Percentage-point changes show `pp`; percentage changes show `%`.
- [ ] Race and sprint counts stay visible as context for annual points.

## Drill-through setup (done once in Desktop)

1. On Race Details, add a table visual on `FactGrandPrixEntries` (race name
   and date via `DimRace`, driver via `DimDriver`, Team via
   `DimConstructor`, `DimStatus[status]`, `Grand Prix Finishing Position
   Display`, `Grand Prix Result Points Display`) and a second table on
   `FactSprintResults` with the sprint display measures.
2. On Race Details, set drill-through filters: `DimDriver[driverId]`,
   `DimConstructor[constructorId]`, `DimSeason[year]`, `DimRace[raceId]`.
3. Add a Back button to Race Details.
4. On Overview and Yearly Comparisons visuals, keep drill-through enabled for
   driver, Team, season, and race contexts.

## Page: Race Details and navigation

- [ ] Drill-through from an Overview or Yearly Comparisons visual reaches the
      matching records with the selected context preserved.
- [ ] Grand Prix and sprint records are identifiable as separate tables;
      DNF/DSQ rows show N/A for the missing position but keep the recorded
      status (for example Accident, Collision, Disqualified).
- [ ] Back navigation returns to the originating page and investigation.
- [ ] Page navigation buttons reach Overview, Yearly Comparisons, and Race
      Details.
- [ ] Race/circuit filtering on Race Details never changes the Full-season
      standings labels or values on the other pages.

## Reset controls

- [ ] Create bookmarks named Reset Overview and Reset Yearly Comparisons that
      clear slicers and restore documented defaults (Yearly Comparisons back
      to 2024 versus 2023).
- [ ] After narrowing or emptying a selection (for example a driver plus a
      season they did not race), the reset control restores the default
      presentation state.

## Evidence

For each unchecked box above, capture the actual observed output. Keep
automated checks (`powerbi/validate_*.py`) separate from these Desktop
observations in the final submission notes.
