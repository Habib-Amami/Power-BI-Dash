"""Validate the independent source expectations for the ticket #13 comparisons."""

import csv
import math
from collections import defaultdict
from pathlib import Path


DATA_DIR = Path(__file__).parents[1] / "data" / "raw"
START_YEAR = 2015
END_YEAR = 2024

VERSTAPPEN_DRIVER_ID = 830
BEARMAN_DRIVER_ID = 860
RUSSELL_DRIVER_ID = 847


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA_DIR / name).open(newline="", encoding="utf-8-sig") as source:
        return list(csv.DictReader(source))


def main() -> None:
    races = read_csv("races.csv")
    results = read_csv("results.csv")
    sprints = read_csv("sprint_results.csv")
    driver_standings = read_csv("driver_standings.csv")
    race_by_id = {int(row["raceId"]): row for row in races}

    def year_of(row: dict[str, str]) -> int:
        return int(race_by_id[int(row["raceId"])]["year"])

    scoped_races = {
        race_id: row
        for race_id, row in race_by_id.items()
        if START_YEAR <= int(row["year"]) <= END_YEAR
    }
    years = {int(row["year"]) for row in scoped_races.values()}
    if min(years) != START_YEAR:
        raise SystemExit(f"The study begins at {min(years)}, not {START_YEAR}")

    gp = [row for row in results if int(row["raceId"]) in scoped_races]
    sprint_rows = [row for row in sprints if int(row["raceId"]) in scoped_races]

    def season_stats(rows: list[dict[str, str]], season: int) -> dict:
        rows = [row for row in rows if year_of(row) == season]
        return {
            "races": len({int(row["raceId"]) for row in rows}),
            "entries": len(rows),
            "points": sum(float(row["points"]) for row in rows),
        }

    expected = {
        "gp_2024": {"races": 24, "entries": 479, "points": 2443.0},
        "gp_2023": {"races": 22, "entries": 440, "points": 2242.0},
        "sprint_2024": {"races": 6, "entries": 120, "points": 216.0},
        "sprint_2023": {"races": 6, "entries": 120, "points": 216.0},
    }
    actual = {
        "gp_2024": season_stats(gp, 2024),
        "gp_2023": season_stats(gp, 2023),
        "sprint_2024": season_stats(sprint_rows, 2024),
        "sprint_2023": season_stats(sprint_rows, 2023),
    }
    if actual != expected:
        raise SystemExit(f"Season context failed: {actual} != {expected}")

    final_race = {}
    for race_id, row in scoped_races.items():
        season = int(row["year"])
        if season not in final_race or int(row["round"]) > int(
            scoped_races[final_race[season]]["round"]
        ):
            final_race[season] = race_id
    final_race_ids = set(final_race.values())

    terminal = [
        row
        for row in driver_standings
        if int(row["raceId"]) in final_race_ids
        and year_of(row) in (2023, 2024)
    ]

    def championship_points(season: int, driver_id: int) -> float:
        return next(
            float(row["points"])
            for row in terminal
            if year_of(row) == season and int(row["driverId"]) == driver_id
        )

    if championship_points(2024, VERSTAPPEN_DRIVER_ID) != 437.0:
        raise SystemExit("Verstappen 2024 championship points expected 437")
    if championship_points(2023, VERSTAPPEN_DRIVER_ID) != 575.0:
        raise SystemExit("Verstappen 2023 championship points expected 575")

    def driver_rate(season: int, driver_id: int) -> tuple[int, int, float]:
        rows = [
            row
            for row in gp
            if year_of(row) == season and int(row["driverId"]) == driver_id
        ]
        entries = len(rows)
        wins = sum(row["position"] == "1" for row in rows)
        if entries == 0:
            return 0, 0, float("nan")
        return entries, wins, wins / entries

    entries_2024, wins_2024, rate_2024 = driver_rate(2024, VERSTAPPEN_DRIVER_ID)
    entries_2023, wins_2023, rate_2023 = driver_rate(2023, VERSTAPPEN_DRIVER_ID)
    if (entries_2024, wins_2024) != (24, 9) or (entries_2023, wins_2023) != (22, 19):
        raise SystemExit("Verstappen 2024/2023 win scenario failed")
    pp_change = (rate_2024 - rate_2023) * 100
    if not math.isclose(pp_change, -48.8636363636, abs_tol=1e-6):
        raise SystemExit(f"Unexpected rate change in percentage points: {pp_change}")

    # Missing prior-year participation: Bearman has 2024 entries but none in
    # 2023, so his 2023 side is N/A, never a zero baseline.
    bearman_2024 = driver_rate(2024, BEARMAN_DRIVER_ID)[0]
    bearman_2023 = driver_rate(2023, BEARMAN_DRIVER_ID)[0]
    if bearman_2023 != 0 or bearman_2024 == 0:
        raise SystemExit(
            f"Bearman scenario failed: 2023 entries {bearman_2023}, "
            f"2024 entries {bearman_2024}"
        )

    # Zero baseline: Russell has 2019 entries with 0.0 result points and 2020
    # entries with 3.0 points, so the percentage change is N/A while the
    # prior-year value itself is a recorded 0.
    russell = {
        season: (
            len(
                [
                    row
                    for row in gp
                    if year_of(row) == season
                    and int(row["driverId"]) == RUSSELL_DRIVER_ID
                ]
            ),
            sum(
                float(row["points"])
                for row in gp
                if year_of(row) == season
                and int(row["driverId"]) == RUSSELL_DRIVER_ID
            ),
        )
        for season in (2019, 2020)
    }
    if russell != {2019: (21, 0.0), 2020: (17, 3.0)}:
        raise SystemExit(f"Zero-baseline scenario failed: {russell}")

    print("Yearly comparison validation passed:")
    print(f"- 2024 vs 2023: Grand Prix {actual['gp_2024']['races']} vs "
          f"{actual['gp_2023']['races']} races; result points "
          f"{actual['gp_2024']['points']:g} vs {actual['gp_2023']['points']:g}")
    print(f"- sprint result points {actual['sprint_2024']['points']:g} vs "
          f"{actual['sprint_2023']['points']:g}; sprint races "
          f"{actual['sprint_2024']['races']} vs {actual['sprint_2023']['races']}")
    print("- Verstappen: championship 437 vs 575; win rate 37.5% vs 86.4% "
          "= -48.9 percentage points")
    print("- Bearman has 2024 entries but no 2023 participation: previous-year "
          "side is N/A, not zero")
    print("- Russell 2019: 21 entries, 0.0 result points -> zero baseline, "
          "percentage change is N/A while the prior value stays 0")
    print("- 2015 is the study boundary: no preceding season exists")


if __name__ == "__main__":
    main()
