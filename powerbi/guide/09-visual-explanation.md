# Visual-by-visual explanation (presenter's reference)

Use this page while presenting. For every visual element it gives:

- **What it shows** — the question it answers.
- **How to read it** — the one thing the viewer must understand.
- **What to say** — a sentence you can read out.
- **What to do** — the interaction to demonstrate.

`03-page-designs.md` is the build sheet (positions, fields). This file is the
narration sheet. The timed walkthrough is in `05-demo-script.md`.

## Chart-type cheat sheet

| Visual type | Use it for | In this report |
| --- | --- | --- |
| Card | One headline number | KPI totals, sprint counts |
| Bar chart | Ranking across names | Wins by driver |
| Matrix | Comparing several measures with their denominators | Team comparison, yearly comparison panels |
| Line/column chart | Change over time | Points and wins by season |
| Table | Evidence rows behind a summary | Race Details |
| Slicer | Narrowing the data | Season, driver, Team, circuit, comparator |
| Text box / note card | Explaining meaning | Definitions, N/A rules, sprint availability |
| Button | Navigation and reset | Page navigation, Back, Reset filters |

Voice rule: **title asks the question, the visual answers it, you explain
why it matters.** Never read every number — point at the shape, then at one
concrete value.

---

## Page 1 — Overview

**Opening sentence:** "This page answers: what is in the study, and who
performed best?"

### 1. Header + subtitle

- **Shows:** the page name and a plain-language promise.
- **Say:** "Everything here comes from ten seasons of Formula 1, 2015 to
  2024. I explain the sport as I go, so no prior knowledge is needed."

### 2. Filter panel (Season, Driver, Team, Circuit)

- **Shows:** which slice of the data is active.
- **How to read it:** filters change every count and rate on the page.
- **Say:** "These four filters narrow the analysis. Season is a year,
  Driver is a person, Team is the racing team, and Circuit is the track."
- **Do:** open the Season dropdown once so the viewer sees the ten years.

### 3. Reset filters button

- **Shows:** a way back to the documented starting view.
- **Say:** "One click restores the defaults, so a presentation can never get
  stuck in a strange filter state."
- **Do:** press it after demonstrating filters.

### 4. Selection context bar

- **Shows:** the active filters written out in words.
- **How to read it:** "All" means nothing is filtered; "Multiple" means more
  than one item is selected.
- **Say:** "This line always tells the audience exactly what they are
  looking at."
- **Do:** select 2024 and point at the bar changing to "Season: 2024".

### 5. KPI cards (races, entries, wins, podiums)

- **Shows:** four headline counts for the current selection.
- **How to read it:** races are events; entries are driver participations.
- **Say:** "In the whole study there are **209 races** and **4,219 driver
  entries**. With 2024 selected: **24 races**, **479 entries**, **24 wins**
  and **72 podium finishes**. The 72 makes sense because 24 races × 3 podium
  places = 72."
- **Why entries:** "An entry is one driver in one race. A retirement still
  counts, so I say entries, not starts."
- **Do:** select 2024 and let the four numbers update.

### 6. "Who won the most Grand Prix races?" bar chart

- **Shows:** the ranking of drivers by Grand Prix wins.
- **How to read it:** bar length = number of races won in the selection;
  sorting is largest first.
- **Say:** "A Grand Prix is the main race of a weekend. This chart is a
  ranking, so the longest bar is the most successful driver in the current
  filter."
- **Do:** hover one bar to show the tooltip with the exact count.

### 7. Team comparison matrix

- **Shows:** a fair team comparison, column by column.
- **How to read it:** teams race two cars, so the denominator is **races
  entered**, not driver entries.
- **Say, column by column:**
  - **Races** — "how many races the team entered."
  - **Wins** — "races won."
  - **Win %** — "wins divided by races entered."
  - **Podium races** — "races where at least one of its drivers reached the
    top three."
  - **Podium-race %** — "podium races divided by races entered."
  - **Podium finishes** — "individual top-three finishes; two drivers on the
    podium in one race gives two finishes but one podium race."
- **Concrete example (select 2024, Red Bull context if available):** "Red
  Bull had **48 driver entries but only 24 race appearances**, won **9 of
  24** (37.5%) and had **18 podium finishes across 14 podium races** (58.3%
  of its races)."
- **Do:** sort by Wins and point at the gap between podium finishes and
  podium races for one team.

### 8. Sprint strip (three cards + availability note)

- **Shows:** sprint races as a separate event type.
- **How to read it:** sprints have their own wins, podiums and points; they
  never enter Grand Prix totals.
- **Say:** "Sprints are shorter races introduced in 2021. The study has
  **18 sprint races**; 2024 has **6 sprint races, 6 sprint wins and 18
  sprint podium finishes**. Grand Prix numbers stayed exactly the same when
  sprint data was added."
- **Do:** select 2019. The note appears: "No sprint results recorded…" —
  "we show an explanation, not a misleading zero."

### 9. Full-season standings strip (two tables)

- **Shows:** the official season-end championship table for drivers and
  teams, labeled "Full-season standings".
- **How to read it:** these are championship points from the **last race of
  the season**, not sums of race points.
- **Say:** "Verstappen won 2024 with **437** championship points; McLaren won
  the teams' title with **666**."
- **Do:** with 2024 selected, choose one circuit (e.g. Silverstone). The
  standings **do not change** — "championship points belong to the whole
  season; a circuit filter cannot re-attribute them."
- **Do:** select a Team and point at the driver table — "a team filter does
  not move a driver's championship total to that team."

### 10. Explanation box (left panel)

- **Shows:** the definitions of entry, podium, Team, N/A.
- **Say:** "The page explains its own vocabulary, so the audience never has
  to guess what 'entry' or 'podium' means."

---

## Page 2 — Yearly Comparisons

**Opening sentence:** "This page compares one season with the year before,
and shows how performance moved across ten seasons."

### 1. Comparator slicer (Season)

- **Shows:** the season being compared.
- **How to read it:** the previous side is always the calendar year before —
  not "whatever else is selected elsewhere".
- **Say:** "The page opens at **2024 versus 2023** so the newest comparison
  is immediately visible. Selecting 2015 has no 2014 baseline, so the
  comparison becomes N/A by design."

### 2. Selection note (context bar)

- **Shows:** a sentence naming both years.
- **Say:** "Season 2024 versus season 2023" — "so there is never ambiguity
  about which two years are on screen."

### 3. Season exposure matrix

- **Shows:** Grand Prix and sprint race counts for both years.
- **How to read it:** points are only comparable with their race exposure.
- **Say:** "2024 had **24 Grand Prix races versus 22 in 2023**, and **6
  sprint races in both years**. More races partly explains more total
  points."

### 4. Four comparison panels (points totals)

- **Shows:** selected season, previous season, and percentage change.
- **How to read it:** totals use **% change**; the change is N/A if the
  previous value is missing or zero.
- **Say, panel by panel:**
  - Grand Prix points: "**2,443 versus 2,242**, about **+9%**."
  - Sprint points: "**216 versus 216**, so **0%** change — defined, because
    the baseline is not zero."
  - Driver championship: "Verstappen **437 versus 575**, about **−24%**."
  - Team championship: "the selected team's official season totals, not
    summed race points."
- **Do:** change the comparator to 2015 to show the N/A boundary note.

### 5. "Grand Prix and sprint points by season" chart

- **Shows:** the ten-season trend, with the two event types as separate
  series.
- **How to read it:** columns are Grand Prix points; the line is sprint
  points; the two are never added.
- **Say:** "The trend is the context for the comparison — it shows whether a
  year was unusual across the whole decade."

### 6. "Wins and podium finishes by season" chart

- **Shows:** whether success was concentrated or shared in each season.
- **How to read it:** wins sit far below podiums; the gap is the number of
  drivers who reached the top three without winning.
- **Say:** "In 2024 there were **24 wins and 72 podium finishes**; the shape
  of the two lines shows how dominance changed over the decade."

### 7. Driver comparison matrix

- **Shows:** each driver's selected-season rate, previous-season rate, and
  the change in **percentage points**.
- **How to read it:** columns are win rate, then podium rate, each with the
  previous year and the pp change.
- **Say:** "Verstappen's Grand Prix win rate fell from **86.4% to 37.5%**, a
  change of **−48.9 percentage points**. Percentage points compare rates;
  percent compares totals. A move from 25% to 30% would be +5 pp."
- **Do:** keep 2024 selected and point at Verstappen's row (or use the
  Driver slicer to isolate him).

### 8. Team comparison matrix

- **Shows:** team win rate and podium-race rate, selected vs previous.
- **Say:** "Red Bull's team win rate fell from **95.5% to 37.5%**
  (**−58.0 pp**), and its podium-race rate from **95.5% to 58.3%**
  (**−37.1 pp**). These use races entered, not driver entries."

### 9. N/A explanation box

- **Shows:** the three N/A rules: no 2015 baseline, missing prior-year
  participation, zero baseline.
- **Say:** "N/A is deliberate. A missing previous season is not zero
  performance, and a percentage change from zero is undefined."
- **Optional demonstration:** Driver slicer = Russell, comparator 2020:
  previous season 2019 had entries but **0 result points**, so the previous
  value shows 0 and the percentage change shows N/A.

### 10. Reset button

- **Do:** press it before leaving the page — it restores 2024 versus 2023.

---

## Page 3 — Race Details

**Opening sentence:** "This page answers: show me the actual records behind
a summary."

### 1. Context bar

- **Shows:** the context that arrived through drill-through.
- **Say:** "The context from the summary page is preserved, so the detail
  rows match exactly what was being investigated."
- **Do:** drill through from a driver or Team, then point at the bar.

### 2. Back button

- **Do:** press Back — "it returns to the page and investigation I came
  from."

### 3. Grand Prix table

- **Shows:** one row per recorded driver/race entry.
- **How to read it:** race, season, date, driver, Team, recorded status,
  finishing position, result points.
- **Say:** "Each row is an entry. Where a driver retired or was disqualified,
  the position shows **N/A** but the recorded status — Accident, Collision,
  Disqualified — is still there, and the row still counts in the entry
  totals."
- **Concrete numbers:** "Across the study, **641 Grand Prix entries have no
  classified position** and **2,013 have no finishing time**, yet all of
  them remain as records."
- **Do:** scroll to a DNF row and point at status + N/A.

### 4. Sprint table

- **Shows:** sprint records in a separate table.
- **Say:** "Grand Prix and sprint results are kept apart; a sprint entry
  can never change a Grand Prix total."
- **Do:** point at the sprint section label.

### 5. N/A explanation box

- **Shows:** why missing numbers are N/A, not zero.
- **Say:** "A missing measurement does not erase the underlying record."

---

## If you only have three minutes

1. **Overview, 2024:** 24 races, 479 entries, 24 wins, 72 podiums; Red Bull
   24 appearances from 48 entries; sprint numbers separate.
2. **Yearly Comparisons:** 2024 vs 2023, **2,443 vs 2,242** points (+9%);
   Verstappen's win rate **−48.9 pp**; 2015 shows N/A.
3. **Race Details:** drill through, show one DNF row with status + N/A, press
   Back, press Reset.

## Question → visual map

| If the evaluator asks… | Go to… |
| --- | --- |
| "What is an entry?" | Overview explanation box + KPI cards |
| "Why don't team rates use driver entries?" | Overview team matrix, Red Bull example |
| "What is a podium race?" | Overview team matrix, podium races vs finishes |
| "Are sprints included in the wins?" | Overview sprint strip + Yearly points chart |
| "Why is 2015 N/A?" | Yearly Comparisons, select 2015 |
| "Why is a zero baseline N/A?" | Yearly explainer box + Russell/2020 optional demo |
| "What is the difference between result points and championship points?" | Yearly comparison panels + standings strip |
| "Why do Force India's numbers differ?" | Standings table with the two preserved cases |
| "Show me where a number comes from." | Race Details drill-through |
| "Does a circuit filter change the title?" | Overview standings strip, select a circuit |
