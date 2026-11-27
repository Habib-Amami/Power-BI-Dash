"""Validate the independent source expectations for the ticket #14 details."""

import csv
from collections import Counter
from pathlib import Path


DATA_DIR = Path(__file__).parents[1] / "data" / "raw"
START_YEAR = 2015
END_YEAR = 2024


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA_DIR / name).open(newline="", encoding="utf-8-sig") as source:
        return list(csv.DictReader(source))


def is_missing(value: str) -> bool:
    return value in ("\\N", "")


def main() -> None:
    races = read_csv("races.csv")
    results = read_csv("results.csv")
    sprints = read_csv("sprint_results.csv")
    statuses = read_csv("status.csv")
    race_by_id = {int(row["raceId"]): row for row in races}
    status_by_id = {row["statusId"]: row["status"] for row in statuses}

    def year_of(row: dict[str, str]) -> int:
        return int(race_by_id[int(row["raceId"])]["year"])

    gp = [row for row in results if START_YEAR <= year_of(row) <= END_YEAR]
    sprint_rows = [row for row in sprints if START_YEAR <= year_of(row) <= END_YEAR]

    if len(gp) != 4219:
        raise SystemExit(f"Grand Prix entry count changed: {len(gp)}")

    missing_position = [row for row in gp if is_missing(row["position"])]
    if len(missing_position) != 641:
        raise SystemExit(
            f"Expected 641 entries with a missing position, got {len(missing_position)}"
        )

    # A missing measurement never removes an otherwise valid entry: entries
    # with a missing finishing time remain part of the entry count.
    missing_milliseconds = [row for row in gp if is_missing(row["milliseconds"])]
    if len(missing_milliseconds) != 2013:
        raise SystemExit(
            f"Expected 2013 entries with missing milliseconds, got {len(missing_milliseconds)}"
        )

    # Every missing-position entry keeps a recorded finishing status.
    unrecorded = [
        row for row in missing_position if row["statusId"] not in status_by_id
    ]
    if unrecorded:
        raise SystemExit(
            f"Entries with missing position but unresolvable status: {len(unrecorded)}"
        )

    marker_rows = Counter(
        row["positionText"] for row in missing_position
    )
    if set(marker_rows) - {"D", "E", "R", "W"}:
        raise SystemExit(f"Unexpected positionText markers: {dict(marker_rows)}")

    sprint_missing = [row for row in sprint_rows if is_missing(row["position"])]
    if len(sprint_missing) != 15:
        raise SystemExit(
            f"Expected 15 sprint rows with a missing position, got {len(sprint_missing)}"
        )

    print("Details validation passed:")
    print(f"- {len(gp)} Grand Prix entries retained; "
          f"{len(missing_position)} have a missing classified position and "
          f"{len(missing_milliseconds)} a missing finishing time")
    print("- every missing-position entry keeps a recorded finishing status; "
          f"markers {dict(sorted(marker_rows.items()))}")
    print(f"- {len(sprint_missing)} sprint rows with a missing position stay "
          "available as records")
    print("- missing numeric values are display-level N/A cases, never deleted rows")


if __name__ == "__main__":
    main()
