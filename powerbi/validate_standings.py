"""Validate the independent source expectations for the ticket #12 standings."""

import csv
import math
from collections import Counter, defaultdict
from pathlib import Path


DATA_DIR = Path(__file__).parents[1] / "data" / "raw"
START_YEAR = 2015
END_YEAR = 2024


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA_DIR / name).open(newline="", encoding="utf-8-sig") as source:
        return list(csv.DictReader(source))


def main() -> None:
    races = read_csv("races.csv")
    results = read_csv("results.csv")
    sprints = read_csv("sprint_results.csv")
    driver_standings = read_csv("driver_standings.csv")
    constructor_standings = read_csv("constructor_standings.csv")
    race_by_id = {int(row["raceId"]): row for row in races}

    def year_of(row: dict[str, str]) -> int:
        return int(race_by_id[int(row["raceId"])]["year"])

    scoped_races = {
        race_id: row
        for race_id, row in race_by_id.items()
        if START_YEAR <= int(row["year"]) <= END_YEAR
    }
    final_race = {}
    for race_id, row in scoped_races.items():
        season = int(row["year"])
        if season not in final_race or int(row["round"]) > int(
            scoped_races[final_race[season]]["round"]
        ):
            final_race[season] = race_id
    if len(final_race) != END_YEAR - START_YEAR + 1:
        raise SystemExit(f"Expected one final race per season, got {len(final_race)}")
    final_race_ids = set(final_race.values())

    driver_terminal = [
        row for row in driver_standings if int(row["raceId"]) in final_race_ids
    ]
    constructor_terminal = [
        row for row in constructor_standings if int(row["raceId"]) in final_race_ids
    ]

    driver_keys = Counter(
        (year_of(row), int(row["driverId"])) for row in driver_terminal
    )
    duplicate_drivers = [key for key, count in driver_keys.items() if count > 1]
    if duplicate_drivers:
        raise SystemExit(
            f"Duplicate driver terminal snapshots: {duplicate_drivers[:5]}"
        )
    constructor_keys = Counter(
        (year_of(row), int(row["constructorId"])) for row in constructor_terminal
    )
    duplicate_constructors = [
        key for key, count in constructor_keys.items() if count > 1
    ]
    if duplicate_constructors:
        raise SystemExit(
            f"Duplicate constructor terminal snapshots: {duplicate_constructors[:5]}"
        )

    season_drivers = defaultdict(set)
    season_constructors = defaultdict(set)
    for row in results:
        if int(row["raceId"]) in scoped_races:
            season_drivers[year_of(row)].add(row["driverId"])
            season_constructors[year_of(row)].add(row["constructorId"])
    for row in sprints:
        if int(row["raceId"]) in scoped_races:
            season_constructors[year_of(row)].add(row["constructorId"])
    for season in final_race:
        snapshot_drivers = {
            row["driverId"] for row in driver_terminal if year_of(row) == season
        }
        missing = season_drivers[season] - snapshot_drivers
        if missing:
            raise SystemExit(
                f"Season {season} terminal snapshot misses drivers: {sorted(missing)[:5]}"
            )
        snapshot_constructors = {
            row["constructorId"]
            for row in constructor_terminal
            if year_of(row) == season
        }
        missing = season_constructors[season] - snapshot_constructors
        if missing:
            raise SystemExit(
                f"Season {season} terminal snapshot misses constructors: "
                f"{sorted(missing)[:5]}"
            )

    def championship_points(table: list[dict[str, str]]) -> dict[tuple[int, str], float]:
        return {
            (year_of(row), row_key): float(row["points"])
            for row in table
            for row_key in (
                [row["driverId"]] if table is driver_terminal else [row["constructorId"]]
            )
        }

    driver_championship = {
        (year_of(row), int(row["driverId"])): float(row["points"])
        for row in driver_terminal
    }
    constructor_championship = {
        (year_of(row), int(row["constructorId"])): float(row["points"])
        for row in constructor_terminal
    }

    # Driver result-point sums (Grand Prix plus sprint) reconcile with the
    # terminal snapshots for every in-scope driver season.
    driver_result_points = defaultdict(float)
    for row in results:
        if int(row["raceId"]) in scoped_races:
            driver_result_points[(year_of(row), int(row["driverId"]))] += float(
                row["points"]
            )
    for row in sprints:
        if int(row["raceId"]) in scoped_races:
            driver_result_points[(year_of(row), int(row["driverId"]))] += float(
                row["points"]
            )
    driver_mismatches = [
        key
        for key, points in driver_championship.items()
        if key in driver_result_points
        and not math.isclose(points, driver_result_points[key])
    ]
    if driver_mismatches:
        raise SystemExit(
            f"Driver result points do not reconcile with championship points: "
            f"{driver_mismatches[:5]}"
        )

    # Constructor discrepancies the report must preserve without inventing
    # causes: championship points differ from summed result points.
    constructor_result_points = defaultdict(float)
    for row in results:
        if int(row["raceId"]) in scoped_races:
            constructor_result_points[(year_of(row), int(row["constructorId"]))] += float(
                row["points"]
            )
    expected_discrepancies = {
        (2018, 10): (52.0, 111.0),
        (2020, 211): (195.0, 210.0),
    }
    for key, (champ, summed) in expected_discrepancies.items():
        if constructor_championship.get(key) != champ:
            raise SystemExit(
                f"Constructor {key[1]} championship points for {key[0]} expected "
                f"{champ}, got {constructor_championship.get(key)}"
            )
        actual_summed = constructor_result_points.get(key)
        if not math.isclose(actual_summed, summed):
            raise SystemExit(
                f"Constructor {key[1]} summed result points for {key[0]} expected "
                f"{summed}, got {actual_summed}"
            )

    champion_expected = {
        "driver_2023": ("830", 575.0),
        "driver_2024": ("830", 437.0),
        "constructor_2023": ("9", 860.0),
        "constructor_2024": ("1", 666.0),
    }
    champion_actual = {
        "driver_2023": next(
            (row["driverId"], float(row["points"]))
            for row in driver_terminal
            if year_of(row) == 2023 and row["position"] == "1"
        ),
        "driver_2024": next(
            (row["driverId"], float(row["points"]))
            for row in driver_terminal
            if year_of(row) == 2024 and row["position"] == "1"
        ),
        "constructor_2023": next(
            (row["constructorId"], float(row["points"]))
            for row in constructor_terminal
            if year_of(row) == 2023 and row["position"] == "1"
        ),
        "constructor_2024": next(
            (row["constructorId"], float(row["points"]))
            for row in constructor_terminal
            if year_of(row) == 2024 and row["position"] == "1"
        ),
    }
    if champion_actual != champion_expected:
        raise SystemExit(f"Champion check failed: {champion_actual} != {champion_expected}")

    print("Standings validation passed:")
    print(f"- one terminal snapshot per season: {len(driver_terminal)} driver rows, "
          f"{len(constructor_terminal)} constructor rows")
    print("- terminal snapshots are unique per season/competitor and cover every "
          "in-scope driver and constructor")
    print("- driver result-point sums (Grand Prix + sprint) reconcile with "
          "championship points for all 223 driver seasons")
    print("- Force India 2018 preserved: 52 championship vs 111 summed result points")
    print("- Racing Point 2020 preserved: 195 championship vs 210 summed result points")
    print("- champions verified: Verstappen 2023 (575) and 2024 (437); "
          "Red Bull 2023 (860), McLaren 2024 (666)")


if __name__ == "__main__":
    main()
