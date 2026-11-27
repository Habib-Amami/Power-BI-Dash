"""Validate the independent source expectations for the ticket #11 sprint."""

import csv
from collections import Counter
from pathlib import Path


DATA_DIR = Path(__file__).parents[1] / "data" / "raw"
START_YEAR = 2015
END_YEAR = 2024


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA_DIR / name).open(newline="", encoding="utf-8-sig") as source:
        return list(csv.DictReader(source))


def podium(row: dict[str, str]) -> bool:
    position = row["position"]
    return position not in ("\\N", "") and 1 <= int(position) <= 3


def main() -> None:
    races = read_csv("races.csv")
    results = read_csv("results.csv")
    sprints = read_csv("sprint_results.csv")
    statuses = read_csv("status.csv")
    race_by_id = {int(row["raceId"]): row for row in races}

    def year_of(row: dict[str, str]) -> int:
        return int(race_by_id[int(row["raceId"])]["year"])

    scoped_sprints = [
        row for row in sprints if START_YEAR <= year_of(row) <= END_YEAR
    ]

    expected = {
        "races": 18,
        "rows": 360,
        "wins_2024": 6,
        "podium_finishes_2024": 18,
    }
    rows_2024 = [row for row in scoped_sprints if year_of(row) == 2024]
    actual = {
        "races": len({int(row["raceId"]) for row in scoped_sprints}),
        "rows": len(scoped_sprints),
        "wins_2024": sum(row["position"] == "1" for row in rows_2024),
        "podium_finishes_2024": sum(podium(row) for row in rows_2024),
    }
    if actual != expected:
        raise SystemExit(f"Sprint source expectations failed: {actual} != {expected}")

    sprint_years = sorted({year_of(row) for row in scoped_sprints})
    if sprint_years != [2021, 2022, 2023, 2024]:
        raise SystemExit(f"Unexpected sprint season coverage: {sprint_years}")

    keys = [(int(row["raceId"]), int(row["driverId"])) for row in scoped_sprints]
    duplicate_keys = [key for key, count in Counter(keys).items() if count > 1]
    if duplicate_keys:
        raise SystemExit(f"Duplicate sprint driver/race keys: {duplicate_keys[:5]}")

    known_status = {int(row["statusId"]) for row in statuses}
    missing_status = sorted(
        {int(row["statusId"]) for row in scoped_sprints} - known_status
    )
    if missing_status:
        raise SystemExit(f"Sprint status keys missing from status.csv: {missing_status}")

    scoped_results = [
        row for row in results if START_YEAR <= year_of(row) <= END_YEAR
    ]
    gp_entries = len(scoped_results)
    gp_races = len({int(row["raceId"]) for row in scoped_results})
    if (gp_entries, gp_races) != (4219, 209):
        raise SystemExit(
            f"Grand Prix participation changed: {gp_races} races, {gp_entries} entries"
        )
    for row in scoped_sprints:
        if int(row["raceId"]) not in race_by_id:
            raise SystemExit(f"Sprint race id {row['raceId']} is not in races.csv")

    print("Sprint validation passed:")
    print(f"- {actual['races']} sprint races, {actual['rows']} sprint result rows")
    print(f"- 2024: {actual['wins_2024']} sprint wins, "
          f"{actual['podium_finishes_2024']} sprint podium finishes")
    print("- sprint coverage limited to 2021-2024 (earlier seasons show the "
          "no-sprint-results note)")
    print("- sprint driver/race grain is unique and status keys resolve")
    print("- Grand Prix participation unchanged: 209 races, 4,219 entries")


if __name__ == "__main__":
    main()
