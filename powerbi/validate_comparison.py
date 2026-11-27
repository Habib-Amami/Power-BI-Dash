"""Validate the independent source expectations for the ticket #10 comparison."""

import csv
from collections import Counter
from pathlib import Path


DATA_DIR = Path(__file__).parents[1] / "data" / "raw"
START_YEAR = 2015
END_YEAR = 2024

VERSTAPPEN_DRIVER_ID = 830
RED_BULL_CONSTRUCTOR_ID = 9
MERCEDES_CONSTRUCTOR_ID = 131
ABU_DHABI_2015_RACE_ID = 945


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA_DIR / name).open(newline="", encoding="utf-8-sig") as source:
        return list(csv.DictReader(source))


def podium(row: dict[str, str]) -> bool:
    position = row["position"]
    return position not in ("\\N", "") and 1 <= int(position) <= 3


def main() -> None:
    races = read_csv("races.csv")
    results = read_csv("results.csv")
    race_by_id = {int(row["raceId"]): row for row in races}

    scoped_results = [
        row
        for row in results
        if START_YEAR <= int(race_by_id[int(row["raceId"])]["year"]) <= END_YEAR
    ]
    keys = [(int(row["raceId"]), int(row["driverId"])) for row in scoped_results]
    duplicate_keys = [
        key for key, count in Counter(keys).items() if count > 1
    ]
    if duplicate_keys:
        raise SystemExit(f"Duplicate driver/race keys found: {duplicate_keys[:5]}")

    def rows_2024() -> list[dict[str, str]]:
        return [
            row
            for row in scoped_results
            if race_by_id[int(row["raceId"])]["year"] == "2024"
        ]

    def wins(rows: list[dict[str, str]]) -> int:
        return sum(row["position"] == "1" for row in rows)

    def podium_finishes(rows: list[dict[str, str]]) -> int:
        return sum(podium(row) for row in rows)

    expected = {
        "wins_2024": 24,
        "podium_finishes_2024": 72,
    }
    actual = {
        "wins_2024": wins(rows_2024()),
        "podium_finishes_2024": podium_finishes(rows_2024()),
    }
    if actual != expected:
        raise SystemExit(f"Comparison source expectations failed: {actual} != {expected}")

    fractional_rows = [
        row
        for row in scoped_results
        if "." in row["points"] and float(row["points"]) % 1 != 0
    ]
    if len(fractional_rows) != 3:
        raise SystemExit(
            f"Expected 3 fractional result-point rows in scope, got {len(fractional_rows)}"
        )
    if not any(row["points"] == "12.5" for row in fractional_rows):
        raise SystemExit("The 12.5-point half-distance race record is missing")

    # Driver scenario: entries keep every recorded outcome in the denominator.
    verstappen_2024 = [
        row for row in rows_2024() if int(row["driverId"]) == VERSTAPPEN_DRIVER_ID
    ]
    driver_expected = {
        "entries": 24,
        "wins": 9,
        "podium_finishes": 14,
        "result_points": 399.0,
    }
    driver_actual = {
        "entries": len(verstappen_2024),
        "wins": wins(verstappen_2024),
        "podium_finishes": podium_finishes(verstappen_2024),
        "result_points": sum(float(row["points"]) for row in verstappen_2024),
    }
    if driver_actual != driver_expected:
        raise SystemExit(
            f"Driver scenario failed: {driver_actual} != {driver_expected}"
        )
    if driver_actual["entries"] / driver_actual["wins"] != 24 / 9:
        raise SystemExit("Driver win rate denominator is not the entry count")

    # Team scenario: race appearances count races, not driver entries.
    red_bull_2024 = [
        row for row in rows_2024() if int(row["constructorId"]) == RED_BULL_CONSTRUCTOR_ID
    ]
    team_expected = {
        "entries": 48,
        "race_appearances": 24,
        "win_races": 9,
        "podium_races": 14,
        "podium_finishes": 18,
    }
    team_actual = {
        "entries": len(red_bull_2024),
        "race_appearances": len({int(row["raceId"]) for row in red_bull_2024}),
        "win_races": len(
            {int(row["raceId"]) for row in red_bull_2024 if row["position"] == "1"}
        ),
        "podium_races": len(
            {int(row["raceId"]) for row in red_bull_2024 if podium(row)}
        ),
        "podium_finishes": podium_finishes(red_bull_2024),
    }
    if team_actual != team_expected:
        raise SystemExit(f"Team scenario failed: {team_actual} != {team_expected}")

    # Two-podium scenario: two podium finishes, one team podium race.
    abu_dhabi_2015 = [
        row
        for row in scoped_results
        if int(row["raceId"]) == ABU_DHABI_2015_RACE_ID
        and int(row["constructorId"]) == MERCEDES_CONSTRUCTOR_ID
    ]
    scenario_expected = {
        "entries": 2,
        "wins": 1,
        "podium_finishes": 2,
        "podium_races": 1,
    }
    scenario_actual = {
        "entries": len(abu_dhabi_2015),
        "wins": wins(abu_dhabi_2015),
        "podium_finishes": podium_finishes(abu_dhabi_2015),
        "podium_races": len(
            {int(row["raceId"]) for row in abu_dhabi_2015 if podium(row)}
        ),
    }
    if scenario_actual != scenario_expected:
        raise SystemExit(
            f"Two-podium scenario failed: {scenario_actual} != {scenario_expected}"
        )

    print("Comparison validation passed:")
    print(f"- 2024: {actual['wins_2024']} Grand Prix wins, "
          f"{actual['podium_finishes_2024']} podium finishes")
    print("- fractional result points preserved (3 rows, including 12.5)")
    print("- Verstappen 2024: 24 entries / 9 wins / 14 podium finishes; "
          "entry-based denominators")
    print("- Red Bull 2024: 48 entries -> 24 race appearances; "
          "9/24 win rate, 14/24 podium-race rate, 18 podium finishes")
    print("- Abu Dhabi 2015 Mercedes: 2 podium finishes -> 1 team podium race")
    print("- driver/race entry grain is still unique")


if __name__ == "__main__":
    main()
