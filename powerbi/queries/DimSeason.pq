let
    // Distinct seasons from the scoped race calendar. This table becomes the
    // report's season slicer so that one selection filters race results and
    // season-end standings, while race and circuit filters cannot flow back
    // and reattribute full-season championship points.
    Source = Table.SelectColumns(DimRace, {"year"}),
    DistinctYears = Table.Distinct(Source),
    SortedYears = Table.Sort(DistinctYears, {{"year", Order.Ascending}})
in
    SortedYears
