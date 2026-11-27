# Report build guide

This folder explains how to turn the code in `powerbi/` into the finished
multi-page Power BI report, including how to explain every metric to an
evaluator who does not know Formula 1.

## Audience

- **You** — building the report in Power BI Desktop on Windows.
- **Your teacher** — reading plain-language descriptions and watching a demo
  of the finished report.

## Read in this order

| File | What it gives you |
| --- | --- |
| `01-build-guide.md` | Step-by-step build: parameter, queries, model, measures, theme, interactions. |
| `02-metrics-reference.md` | Every measure in plain English: what it means, how it is calculated, an example from the data, and how to format it. |
| `03-page-designs.md` | The multi-page layout: exact visuals, fields, positions, colors, and copy-paste text boxes. |
| `04-f1-primer.md` | A short Formula 1 primer written for someone who has never watched a race. Use it for the report and the presentation. |
| `05-demo-script.md` | A timed presentation script with the exact numbers to say. |
| `06-troubleshooting.md` | Fixes for the mistakes that are easy to make in this model. |
| `07-data-diagram.md` | Mermaid diagrams of the star schema, the CSV → Power Query lineage, and the points distinctions. |
| `08-f1-explained.md` | The fuller F1 explanation: season, race weekend, laps, points, teams, circuits, vocabulary, and what the dataset covers. |
| `09-visual-explanation.md` | Presenter's narration sheet: for every visual, what it shows, how to read it, what to say, and what to click. |

## Before you start

- Windows machine with **Power BI Desktop** (free from the Microsoft Store).
- This repository copied to the machine, including `data/raw/`.
- Python is optional, but running `python powerbi/validate_final.py` first
  confirms that the data files are intact and prints the numbers the report
  must show.

## Golden rules

1. Use the provided measures. Never drop a raw numeric column into a visual
   and let Power BI auto-sum it.
2. Put the season slicer on `DimSeason[year]`. Never use `DimRace[year]` for
   the season filter.
3. Keep `YearComparison` disconnected from every table.
4. Labels say **entries**, not starts: a retirement is still an entry.
5. **N/A** means "not defined in this context", never zero.
6. Grand Prix results and sprint results are separate event types and never
   add together.
