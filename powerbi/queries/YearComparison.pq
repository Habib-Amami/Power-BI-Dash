let
    // Disconnected selector for the Yearly Comparisons page. It must stay
    // unrelated to every other table: the comparison measures shift the year
    // context with TREATAS so the previous year can differ from any selection
    // elsewhere in the report. Put the page slicer on YearComparison[year] and
    // leave its default at 2024 so the page opens at 2024 versus 2023.
    Years = {2015..2024},
    ToTable = Table.FromList(Years, Splitter.SplitByNothing(), {"year"}),
    Typed = Table.TransformColumnTypes(ToTable, {{"year", Int64.Type}})
in
    Typed
