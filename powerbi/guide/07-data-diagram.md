# Data diagrams (Mermaid)

These diagrams render on GitHub and in any Markdown viewer with Mermaid
support. They document the same model as `powerbi/model.md`; if a diagram and
the model doc ever disagree, `model.md` and the query files win.

## 1. Star schema (semantic model)

Solid relationships are one-to-many, single direction, dimension → fact. The
three facts keep separate grains: Grand Prix entries, sprint results, and
season-end standings.

```mermaid
erDiagram
    DimSeason {
        int year PK
    }
    DimRace {
        int raceId PK
        int year FK
        int round
        int circuitId FK
        string name
        date date
    }
    DimDriver {
        int driverId PK
        string driverRef
        int number
        string code
        string forename
        string surname
        date dob
        string nationality
        string Driver "forename + surname (calculated)"
    }
    DimConstructor {
        int constructorId PK
        string constructorRef
        string Team "renamed from name"
        string nationality
    }
    DimCircuit {
        int circuitId PK
        string circuitRef
        string name
        string location
        string country
        float lat
        float lng
        int alt
    }
    DimStatus {
        int statusId PK
        string status
    }
    FactGrandPrixEntries {
        int resultId PK
        int raceId FK
        int driverId FK
        int constructorId FK
        int statusId FK
        int position "nullable: DNF/DQ have none"
        string positionText
        int grid
        float points "fractional allowed"
        int laps
        int milliseconds "nullable"
    }
    FactSprintResults {
        int resultId PK
        int raceId FK
        int driverId FK
        int constructorId FK
        int statusId FK
        int position "nullable"
        string positionText
        int grid
        float points
        int laps
        int milliseconds "nullable"
    }
    FactDriverSeasonStandings {
        int year PK "terminal snapshot only"
        int driverId PK
        float points
        int position
        int wins
    }
    FactConstructorSeasonStandings {
        int year PK "terminal snapshot only"
        int constructorId PK
        float points
        int position
        int wins
    }
    YearComparison {
        int year "disconnected selector"
    }

    DimSeason ||--o{ DimRace : "year"
    DimCircuit ||--o{ DimRace : "circuitId"
    DimRace ||--o{ FactGrandPrixEntries : "raceId"
    DimDriver ||--o{ FactGrandPrixEntries : "driverId"
    DimConstructor ||--o{ FactGrandPrixEntries : "constructorId"
    DimStatus ||--o{ FactGrandPrixEntries : "statusId"
    DimRace ||--o{ FactSprintResults : "raceId"
    DimDriver ||--o{ FactSprintResults : "driverId"
    DimConstructor ||--o{ FactSprintResults : "constructorId"
    DimStatus ||--o{ FactSprintResults : "statusId"
    DimSeason ||--o{ FactDriverSeasonStandings : "year"
    DimSeason ||--o{ FactConstructorSeasonStandings : "year"
    DimDriver ||--o{ FactDriverSeasonStandings : "driverId"
    DimConstructor ||--o{ FactConstructorSeasonStandings : "constructorId"
```

### Facts and their grains

| Fact | One row means | Filtered by | Not filtered by |
| --- | --- | --- | --- |
| `FactGrandPrixEntries` | One recorded driver participation in one Grand Prix, including retirements and disqualifications | Season, driver, Team, circuit, status | — |
| `FactSprintResults` | One recorded driver participation in one sprint | Season, driver, Team, circuit, status | — |
| `FactDriverSeasonStandings` | One driver's season-end championship row (final-round snapshot) | Season, driver | Race, circuit, Team |
| `FactConstructorSeasonStandings` | One Team's season-end championship row (final-round snapshot) | Season, Team | Race, circuit, driver |

### Why the model is shaped this way

- **Two season paths.** `DimSeason` filters `DimRace` (and therefore race
  results) **and** the standings facts. A race or circuit selection lives on
  the `DimRace` side, so it can never flow into the standings. That keeps
  "Full-season standings" genuinely full-season.
- **No `DimRace` → standings link.** Standings facts carry `year`, not
  `raceId`. Linking them by `raceId` would show one round's cumulative
  snapshot when a race is selected.
- **Two facts, not one.** Grand Prix and sprint results stay separate so
  sprint wins/points can never inflate Grand Prix totals or rate
  denominators.
- **No driver ↔ Team shortcut.** Drivers and Teams connect only through a
  result entry, so a Team filter cannot reattribute a driver's championship
  total.
- **`YearComparison` is deliberately disconnected** (drawn alone). The
  Yearly Comparisons measures shift its year with `TREATAS`, so the
  comparison year and the previous year are independent of every other
  filter.

## 2. Data preparation lineage

Every query reads one CSV through the shared loader. The raw files are never
modified; refresh always reads from the single `pDataFolder` parameter.

```mermaid
flowchart LR
    subgraph RAW["data/raw — supplied CSV snapshot (read-only)"]
        R1["races.csv"]
        R2["results.csv"]
        R3["sprint_results.csv"]
        R4["driver_standings.csv"]
        R5["constructor_standings.csv"]
        R6["drivers.csv"]
        R7["constructors.csv"]
        R8["circuits.csv"]
        R9["status.csv"]
    end

    FX["fxLoadCsv(pDataFolder)<br/>promote headers, convert source<br/>missing markers + empty to null,<br/>apply column types"]

    subgraph PQ["Power Query tables"]
        D1["DimRace<br/>2015–2024 only"]
        D2["DimDriver<br/>drivers in study"]
        D3["DimConstructor<br/>name → Team"]
        D4["DimCircuit<br/>study circuits"]
        D5["DimStatus"]
        D6["DimSeason<br/>distinct years"]
        F1["FactGrandPrixEntries<br/>study scope"]
        F2["FactSprintResults<br/>study scope"]
        F3["FactDriverSeasonStandings<br/>final round per season"]
        F4["FactConstructorSeasonStandings<br/>final round per season"]
        Y1["YearComparison<br/>2015–2024, disconnected"]
    end

    R1 --> D1
    R2 --> F1
    R3 --> F2
    R4 --> F3
    R5 --> F4
    R6 --> D2
    R7 --> D3
    R8 --> D4
    R9 --> D5

    FX -.->|"used by every query"| PQ
    D1 -->|"distinct year"| D6
    D1 -->|"year + round lookup"| F3
    D1 -->|"year + round lookup"| F4
    F1 -->|"driverId list"| D2
    F1 -->|"constructorId list"| D3
    D1 -->|"circuitId list"| D4
    D1 -->|"2015–2024 scope"| F1
    D1 -->|"2015–2024 scope"| F2
```

### Preparation rules the diagram encodes

| Source | Table | Key transformation |
| --- | --- | --- |
| `races.csv` | `DimRace` | Keep `year` 2015–2024; type `date`/`time`. |
| `results.csv` | `FactGrandPrixEntries` | Join `DimRace`, keep in-scope races, then remove the join year. Every row retained, including missing positions/times. |
| `sprint_results.csv` | `FactSprintResults` | Same pattern; sprints exist only 2021–2024 in this snapshot. |
| `driver_standings.csv` | `FactDriverSeasonStandings` | Join year/round, keep only the maximum round per season, drop the race key. |
| `constructor_standings.csv` | `FactConstructorSeasonStandings` | Same terminal-snapshot rule. |
| `drivers.csv` | `DimDriver` | Keep only drivers appearing in `FactGrandPrixEntries`; add display column `Driver = forename & " " & surname`. |
| `constructors.csv` | `DimConstructor` | Keep study constructors; rename `name` → `Team` for display. |
| `circuits.csv` | `DimCircuit` | Keep circuits used by `DimRace`. |
| `status.csv` | `DimStatus` | Pure lookup; keeps Accident, Disqualified, and so on. |
| — | `DimSeason` | Distinct years from `DimRace` (one row per season). |
| — | `YearComparison` | Literal list `{2015..2024}`; no relationship anywhere. |

## 3. Annual points: which measure belongs to which table

```mermaid
flowchart LR
    subgraph GP["Grand Prix"]
        A["FactGrandPrixEntries"]
        A --> A1["Grand Prix Race Count<br/>distinct races"]
        A --> A2["Grand Prix Entry Count<br/>all rows"]
        A --> A3["Grand Prix Win Count<br/>position = 1"]
        A --> A4["Grand Prix Podium Finish Count<br/>position 1–3"]
        A --> A5["Grand Prix Result Points<br/>SUM(points)"]
    end
    subgraph SPR["Sprint"]
        B["FactSprintResults"]
        B --> B1["Sprint Race Count"]
        B --> B2["Sprint Result Points"]
        B --> B3["Sprint Win Count"]
        B --> B4["Sprint Podium Finish Count"]
    end
    subgraph CH["Season-end"]
        C1["FactDriverSeasonStandings"]
        C2["FactConstructorSeasonStandings"]
        C1 --> C3["Driver Championship Points / Position"]
        C2 --> C4["Constructor Championship Points / Position"]
    end
    A5 -.->|"never added to"| B2
    C3 -.->|"not a sum of"| A5
    C4 -.->|"not a sum of"| A5
```

The dashed arrows are the distinctions the dashboard must never blur: Grand
Prix points, sprint points, and championship points are three different
things.
