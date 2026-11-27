"""Run every ticket validator and print the final expected report outputs.

The finished report must reproduce the numbers below in Power BI Desktop.
Automated checks establish the source expectations; the Desktop walkthrough
(powerbi/desktop-checklist.md) validates the refreshed report itself.
"""

import subprocess
import sys
from pathlib import Path


VALIDATORS = [
    "validate_overview.py",
    "validate_comparison.py",
    "validate_sprint.py",
    "validate_standings.py",
    "validate_yearly.py",
    "validate_details.py",
]


def main() -> int:
    here = Path(__file__).parent
    for validator in VALIDATORS:
        result = subprocess.run(
            [sys.executable, str(here / validator)],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            print(f"{validator} FAILED:")
            print(result.stdout)
            print(result.stderr)
            return result.returncode
        print(f"{validator}: ok")

    print()
    print("Final expected report outputs (verify in Power BI Desktop):")
    print("- Unfiltered Overview: 209 Grand Prix races, 4,219 entries")
    print("- Season 2024: 24 races, 479 entries")
    print("- 2024 across the full field: 24 Grand Prix wins, 72 podium finishes")
    print("- Sprint: 18 races, 360 result rows; 2024: 6 sprint wins, "
          "18 sprint podium finishes, 216 sprint result points")
    print("- Grand Prix result points total 21,171.5, preserving fractional "
          "values (including the 12.5-point half-distance race)")
    print("- Standings: one terminal snapshot per season (223 driver rows, "
          "101 constructor rows)")
    print("- Verstappen 2024 championship: 437 points, position 1; "
          "McLaren 2024 constructors: 666 points")
    print("- Preserved discrepancies: Force India 2018 = 52 championship vs "
          "111 summed result points; Racing Point 2020 = 195 vs 210")
    print("- Default yearly comparison: 2024 versus 2023 with Grand Prix "
          "result points 2,443 vs 2,242")
    print("- Rates without an eligible denominator, missing prior-year "
          "participation, 2015 comparisons, and zero baselines show N/A")
    return 0


if __name__ == "__main__":
    sys.exit(main())
