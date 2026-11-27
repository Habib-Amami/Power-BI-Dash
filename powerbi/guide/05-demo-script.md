# Demo script (about 7 minutes)

Use this for the in-person evaluation. Adapt the wording, but keep the order:
the teacher starts with zero Formula 1 knowledge, so explain the sport in
30 seconds before showing numbers.

## 0. Open with the one-sentence explanation (30 s)

> "Formula 1 is a yearly motor-racing championship. Each year has a set of
> races called Grands Prix. Drivers score points, and at the end of the year
> the best driver and the best team are champions. My dashboard compares the
> ten seasons from 2015 to 2024: participation, wins, podiums, points, and
> the official championship standings."

Then: "Everything here comes from one supplied CSV dataset. I did not invent
or merge any team history; the data keeps the supplied team identities."

## 1. Overview (2.5 min)

What to click and say:

1. Leave all filters at All.
   - "The study has **209 Grand Prix races** and **4,219 driver entries**.
     An entry is one driver in one race — a retirement still counts, which is
     why I say entries, not starts."
2. Point at the wins chart.
   - "This ranks drivers by Grand Prix wins. The bars are counts of races,
     so the scale is easy to compare."
3. Point at the team matrix.
   - "Teams race two cars, so I compare teams fairly. Red Bull in 2024 had
     **48 driver entries but only 24 races**, so the team rate uses 24.
     They won **9 of 24** races (37.5%). They reached the podium in **14**
     races, with **18** podium finishes — two drivers can both reach the
     podium in one race, so finishes and podium races are different
     numbers."
4. Select season **2024**.
   - "The counts update: 24 races, 479 entries, 24 wins and 72 podium
     finishes. 24 races × 3 podium places = 72, which checks out."
5. Point at the sprint strip.
   - "Sprints are a separate, shorter race introduced in 2021. In 2024:
     6 sprint races, 6 sprint wins, 18 sprint podium finishes. They are
     never added to Grand Prix totals — the Grand Prix numbers stayed
     exactly the same after introducing sprint data."
6. Select a season before 2021, e.g. 2019.
   - "The sprint section explains that no sprint results exist, instead of
     showing misleading zeros."
7. Point at the standings strip (leave 2024).
   - "These are the official season-end championship points. Verstappen won
     2024 with **437** points; McLaren won the teams' title with **666**."
   - Select a circuit, e.g. Silverstone.
   - "The race counts change, but the full-season standings deliberately do
     not. Championship points cannot be re-attributed to a single circuit."
   - Select Red Bull as the Team, then point at the driver standings.
   - "A team filter does not move a driver's championship points to that
     team; the driver total stays the driver's own total."

## 2. Yearly Comparisons (2.5 min)

1. Open the page; it is already at **2024 versus 2023**.
   - "The page opens on the latest comparison: the selected season against
     the immediately preceding calendar year."
2. Point at the comparison panels.
   - "Grand Prix result points: **2,443 in 2024 versus 2,242 in 2023**, up
     about **9%**. The change is a percentage because it compares totals."
   - "Driver championship points for Verstappen: **437 versus 575**, about
     **−24%** — he won fewer points than the previous year."
3. Point at the rate matrices.
   - "Rate changes use **percentage points**, not percent. Verstappen's win
     rate went from **86.4% to 37.5%**, which is **−48.9 percentage
     points**. If it had gone from 25% to 30%, I would say 5 percentage
     points."
4. Select **2015**.
   - "There is no 2014 in the study, so the previous-year comparison is
     **N/A** by design."
5. Select **2024** again, and point out the notes.
   - "A driver who was not in the previous season shows N/A, not zero. A
     zero previous value also makes the percentage change N/A, because a
     percentage change from zero is undefined."
6. Point at the trend charts.
   - "The two trend charts show the whole ten-season period: Grand Prix
     points, sprint points kept separate, and wins and podium finishes."

## 3. Race Details (1.5 min)

1. Go back to Overview, select a driver (e.g. Verstappen), right-click a bar
   or row > **Drill through > Race Details**.
   - "Drill-through opens the records behind the summary and keeps the
     selected context."
2. Point at the GP table.
   - "Each row is one entry: race, driver, team, recorded status, finishing
     position and points. Where a driver retired or was disqualified, the
     position shows **N/A** but the recorded status is still there — the
     record was not deleted."
3. Point at the sprint table.
   - "Grand Prix and sprint records are separate tables and separate event
     types."
4. Click **Back**.
   - "Back returns to the page I came from."
5. Click **Reset filters**.
   - "Reset restores the documented defaults, including 2024 versus 2023 on
     the comparison page."

## 4. Honesty and scope (30 s)

> "A few limitations are deliberate. The dataset's original download source
> and license are unverified, so I describe it as the supplied CSV snapshot.
> Two team-seasons have championship totals that differ from the sum of
> their race points — Force India 2018 and Racing Point 2020 — and I show
> both numbers without inventing a cause. The study is descriptive: no
> forecasts, no lap-time or pit-stop analysis, and no merged team history."

## Likely questions and short answers

| Question | Answer |
| --- | --- |
| Why "entries" and not "starts"? | A recorded result includes retirements and disqualifications; a start would overstate certainty. |
| Why do a team's rates use races and not driver entries? | A team runs two cars per race, so driver entries double the exposure. The fair denominator for team performance is the number of races it entered. |
| What is a podium race? | A race in which the team had at least one top-three finish; two podiums in one race still count as one podium race. |
| Why is 2015's comparison N/A? | The study starts in 2015, so there is no 2014 baseline. |
| Why is a zero baseline N/A? | Percentage change divides by the previous value; dividing by zero is undefined. |
| Why are championship points sometimes different from race points? | The official standings snapshot and the summed race results differ for two constructor-seasons in the supplied data; the dashboard preserves both without claiming why. |
| Why are Force India and Aston Martin separate? | The data records separate constructor identities; merging them would be an unproven lineage. |
| Why does 2019 show no sprint results? | Sprints were introduced in 2021; the page says so instead of showing zero. |
| What would you add with more time? | More seasons, qualifying context, and a verified data provenance link — but not forecasting inside this study's scope. |
