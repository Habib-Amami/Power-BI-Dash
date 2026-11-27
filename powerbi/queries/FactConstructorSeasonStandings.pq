let
    Source = fxLoadCsv("constructor_standings.csv"),
    SelectedColumns = Table.SelectColumns(
        Source,
        {
            "constructorStandingsId", "raceId", "constructorId", "points",
            "position", "positionText", "wins"
        }
    ),
    Typed = Table.TransformColumnTypes(
        SelectedColumns,
        {
            {"constructorStandingsId", Int64.Type},
            {"raceId", Int64.Type},
            {"constructorId", Int64.Type},
            {"points", type number},
            {"position", Int64.Type},
            {"positionText", type text},
            {"wins", Int64.Type}
        }
    ),
    WithRace = Table.NestedJoin(
        Typed,
        {"raceId"},
        DimRace,
        {"raceId"},
        "Race",
        JoinKind.Inner
    ),
    ExpandedRace = Table.ExpandTableColumn(WithRace, "Race", {"year", "round"}),
    InStudy = Table.SelectRows(ExpandedRace, each [year] >= 2015 and [year] <= 2024),
    // Keep only the final round of each season: one terminal snapshot per
    // season, never summed across cumulative rounds.
    MaxRounds = Table.Group(
        InStudy,
        {"year"},
        {{"FinalRound", each List.Max([round]), Int64.Type}}
    ),
    WithFinal = Table.NestedJoin(
        InStudy,
        {"year"},
        MaxRounds,
        {"year"},
        "Final",
        JoinKind.Inner
    ),
    ExpandedFinal = Table.ExpandTableColumn(
        WithFinal,
        "Final",
        {"FinalRound"},
        {"FinalRound"}
    ),
    Terminal = Table.SelectRows(ExpandedFinal, each [round] = [FinalRound]),
    WithoutHelpers = Table.RemoveColumns(Terminal, {"round", "FinalRound", "raceId"})
in
    WithoutHelpers
