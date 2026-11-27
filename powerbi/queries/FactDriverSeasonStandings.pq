let
    Source = fxLoadCsv("driver_standings.csv"),
    SelectedColumns = Table.SelectColumns(
        Source,
        {
            "driverStandingsId", "raceId", "driverId", "points", "position",
            "positionText", "wins"
        }
    ),
    Typed = Table.TransformColumnTypes(
        SelectedColumns,
        {
            {"driverStandingsId", Int64.Type},
            {"raceId", Int64.Type},
            {"driverId", Int64.Type},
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
    // Standings are cumulative snapshots after each round. Keep only the
    // final round of each season so season-end points are used exactly once
    // and never summed across rounds.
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
