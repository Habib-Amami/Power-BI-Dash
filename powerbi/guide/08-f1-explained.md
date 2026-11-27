# Formula 1 explained in depth (no prior knowledge needed)

The short primer is in `04-f1-primer.md`. This file is the fuller explanation
you can draw on for the presentation, the written report, or questions from
the evaluator.

## The one-sentence version

**Formula 1 is a yearly motor-racing world championship**: drivers race
specially built cars on tracks around the world, score points for finishing
positions, and at the end of the year the driver and the team with the most
points are champions.

The easiest analogy: **a season is a league season, each race is a match, and
the standings are the league table** — except the "players" are cars.

## The season and the two championships

- A **season** is one championship year. This project covers **2015–2024**,
  ten seasons.
- Each season is a series of races called **Grands Prix** (singular: Grand
  Prix). The study contains **209 Grands Prix** — from 19–21 per season in
  the earlier years up to **24 in 2024**.
- There are **two titles** each year:
  - **Drivers' Championship** — the best individual driver.
  - **Constructors' Championship** — the best team. "Constructor" is F1's
    word for a team because the team constructs (builds) the car.

## A race weekend, simply

A Grand Prix weekend is more than one race:

1. **Free practice** — test sessions to set up the car; not scored.
2. **Qualifying** — a timed competition that sets the starting order. The
   fastest driver starts first, in **pole position**. The starting order is
   called the **grid**.
3. **The race** — the main event, usually on Sunday.

Some weekends also have a **sprint**: a shorter second race, usually on
Saturday, with its own smaller points. Sprints were introduced in **2021**;
the study has **18 sprint races**, **6 in 2024**. Sprint races are a separate
event type — a sprint win is *not* a Grand Prix win, which is why the
dashboard never adds them together.

## The race and the laps

- A **lap** is one complete loop of the circuit. Circuits are closed tracks
  of roughly 3–7 km.
- A race is a fixed **number of laps**, chosen so the total distance is about
  **305 km** (Monaco is the famous exception at about 260 km). A short
  circuit therefore means more laps, a long circuit fewer.
- Drivers start from the grid and race wheel-to-wheel. When the leader
  completes the final lap, the **chequered flag** ends the race.
- **Pit stops** — entering the pit lane for fresh tyres or repairs — are part
  of racing but are **outside this project's scope**. The dashboard
  deliberately does not analyse pit stops or lap-by-lap speed.
- The **finishing position** is the order at the flag. Only the **top three**
  are the **podium** (first, second, third).

## Points and standings

- A Grand Prix awards points to the top 10: **25, 18, 15, 12, 10, 8, 6, 4,
  2, 1**.
- A sprint awards smaller points to the top 8.
- Points can be **fractional**: if a race is stopped very early, half points
  may be awarded. The data contains a **12.5-point** result (the 2021
  Belgian Grand Prix), which is why the dashboard keeps decimals.
- **Standings** are the championship table. The source data stores the table
  **after every race** (a cumulative snapshot); the dashboard uses only the
  **final snapshot of each season**, because adding snapshots across rounds
  would double-count points.
- **Result points** (points from one race) and **championship points** (the
  official season total) are different concepts, so the report labels them
  separately. For two team-seasons the official total differs from the
  summed race points (Force India 2018, Racing Point 2020); the report shows
  both without inventing an explanation.

## Teams, drivers and cars

- A team (constructor) normally races **two cars**, so **two drivers per
  team** in each race.
- Teams build the cars and employ hundreds of engineers; drivers are the
  athletes.
- Because a team runs two cars, its **race appearances** are counted once
  per race, not once per driver. In 2024 Red Bull had **48 driver entries
  but only 24 races** — which is why the team rates divide by 24, not 48.
- Teams get renamed, bought, and reorganised: Force India became Racing
  Point, later Aston Martin; Renault became Alpine. The data keeps those as
  **separate identities**, and the dashboard does not merge them into an
  invented "team history".

## Circuits

A **circuit** is the track — Silverstone in Britain, Monza in Italy, Monaco,
and so on. Circuits differ in length, corners, and altitude. The study uses
**32 circuits**. A circuit filter narrows the race results, but **does not
change full-season championship standings** — championship points cannot be
re-attributed to one track.

## Vocabulary seen in results

| Term | Meaning |
| --- | --- |
| **Win** | First place in the event type counted (Grand Prix or sprint). |
| **Podium** | Top-three finish. |
| **Pole position** | First place on the starting grid (qualifying). |
| **Entry** | A recorded driver participation in a race — includes retirements and disqualifications. It is *not* the same as a confirmed start. |
| **DNF / retired** | Started but did not finish (crash, mechanical failure, etc.). |
| **DSQ / disqualified** | Removed from the classification; still counted as an entry. |
| **Fastest lap** | Quickest single lap; in most of the study period it awarded a bonus point to a top-10 driver. The data already includes awarded points. |
| **Season-end standings** | The official championship table after the final race. |

## What the dataset covers (and does not)

| Covered | Not covered |
| --- | --- |
| 2015–2024 seasons, 209 Grands Prix, 4,219 driver entries | Seasons before 2015 / after 2024 |
| Grand Prix results: wins, podiums, result points | Qualifying, lap times, pit stops, tyre strategy, telemetry |
| Sprint results 2021–2024, kept separate | Forecasts or predictions |
| Season-end driver and constructor standings | Merging renamed teams into one lineage |
| Season, driver, team, circuit filters | Live data or scheduled refresh |

## The 60-second version to say out loud

> "Formula 1 is a yearly racing championship. Each year has a series of races
> called Grands Prix on closed circuits. Drivers start from a grid decided by
> qualifying and complete a fixed number of laps; the top three finish on the
> podium and the top ten score points. Teams run two cars each, and there are
> two championships: drivers and teams. My dashboard studies the 2015–2024
> seasons: 209 races and 4,219 driver entries. It compares wins, podiums,
> points and participation-based rates, keeps sprint results separate, and
> shows the official season-end championship standings. It is descriptive,
> not a forecast, and it never merges team identities."
