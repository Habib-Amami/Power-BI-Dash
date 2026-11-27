# Formula 1 primer (for someone who has never watched a race)

Use this to explain the project in the report and during the presentation.
It is deliberately short and avoids racing jargon.

## The 30-second version

Formula 1 is a motor-racing world championship. Each year (a **season**) a
set of races is held at circuits around the world. Each race is called a
**Grand Prix**. Drivers score points according to where they finish, and at
the end of the season the driver and the team with the most points are
champions. This dashboard compares the ten seasons from **2015 to 2024**:
how many races each driver and team entered, how often they won or reached
the podium, how many points they scored, and how their season-end
championship results compare across years.

Think of it as a league table for cars, with two kinds of champions:
**Drivers'** and **Constructors'** (teams).

## Terms

| Term | Meaning |
| --- | --- |
| **Season** | One championship year; e.g. 2024 had 24 Grand Prix races. |
| **Grand Prix** | The main race of a weekend. 209 were held in 2015–2024. |
| **Sprint** | A separate, shorter race held on some weekends, with its own points. Sprints appear in this data from **2021** (18 in total, 6 in 2024). A sprint is **not** a Grand Prix and its results are never added to Grand Prix results. |
| **Driver** | The person racing. 53 drivers appear in the 2015–2024 study. |
| **Constructor / Team** | The team that builds and runs the cars, e.g. Ferrari, McLaren, Red Bull. Each team normally races **two cars**, so a team has two drivers per race. The report displays this as **Team**. In the data there are 18 team identities across the study. |
| **Circuit** | The track where a race is held, e.g. Silverstone or Monza. |
| **Grand Prix entry** | One recorded driver-in-a-race participation. It includes drivers who retired, withdrew, or were disqualified. It is **not** the same as a confirmed start. |
| **Win** | Finishing first in the event type being counted (Grand Prix or sprint). |
| **Podium finish** | Finishing in the top three (first, second, or third). |
| **Team race appearance** | A race in which the team had at least one driver entry, counted **once** even though the team runs two cars. |
| **Team podium race** | A race in which the team had at least one podium finish, counted **once** even if both its drivers reached the podium. |
| **Result points** | Points scored in an individual race (Grand Prix or sprint separately). |
| **Championship points** | The official points total in the season standings, after the final race. |
| **Standings** | The championship table. The source data stores it after every race (cumulative); the dashboard uses only the **final** snapshot of each season, because adding snapshots across rounds would double-count. |
| **DNF / retired** | "Did not finish": the driver started but did not complete the race. |
| **DSQ / disqualified** | Removed from the classification. Still counted as an entry. |

## How points work (as in this data)

- Grand Prix: the top 10 score 25, 18, 15, 12, 10, 8, 6, 4, 2, 1.
- Sprint: the top 8 score 8, 7, 6, 5, 4, 3, 2, 1 (2021 sprints used a
  slightly different scale; the data records the actual points).
- Points can be fractional: if a race is stopped early, half points may be
  awarded. The dataset contains one 12.5-point result (the 2021 Belgian
  Grand Prix), which is why the dashboard keeps decimals.
- The **fastest lap** point existed in most of the study period; the data
  already includes whatever points were awarded, so the dashboard never
  recalculates the scoring rules.

## Why a team is not always one name for ten years

Teams are bought, renamed, and reorganised. Force India became Racing Point,
which later became Aston Martin; Renault became Alpine. The supplied data
records **separate constructor identities** for these. The dashboard keeps
them separate — it does not invent a merged "team history", because merging
would be an assumption the data does not prove. This is also why the report
sometimes says "supplied constructor identities".

## Why championship points can differ from adding race points

For drivers in this data, the season total equals the sum of the driver's
race and sprint points. For two team-seasons there are differences in the
source:

- Force India, 2018: **52** championship points in the standings versus
  **111** from the recorded race results.
- Racing Point, 2020: **195** versus **210**.

The dashboard preserves the official standings values and shows both
concepts with different names. It does **not** claim to know why the source
differs; the project is honest about that.

## What the dashboard deliberately does not cover

- Qualifying, lap-by-lap pace, pit stops, tyre strategy, telemetry.
- Predictions, forecasts, or "who is the best driver of all time" claims.
- Seasons before 2015 or after 2024.
- Merging team identities into a single history.

## Numbers to remember for the presentation

| Fact | Value |
| --- | --- |
| Study window | 2015–2024 (10 seasons) |
| Grand Prix races | 209 |
| Driver Grand Prix entries | 4,219 |
| 2024 season | 24 races, 479 entries, 24 wins, 72 podium finishes |
| Sprint coverage | 2021–2024: 18 sprint races, 360 result rows |
| 2024 sprints | 6 sprint races, 6 wins, 18 podium finishes |
| 2024 drivers' champion | Max Verstappen, 437 points (2023: 575) |
| 2024 constructors' champion | McLaren, 666 points |
| Total Grand Prix result points | 21,171.5 |
