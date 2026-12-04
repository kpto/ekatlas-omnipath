"""Project each binding row onto the protein and the chemical it names."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.derived.stitch_pairs.relation import StitchPairs


rows = StitchPairs.row_source()


class StitchProteinSideRows(Stage(rows)):
    options = StageOptions(
        name="stitch_protein_side_rows",
        definition=Definition(
            grain="one row per binding, naming the protein symbol",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        rows.shape.symbol.append("::").append(rows.shape.chemical),
        meaning=Omitted,
    )
    symbol = computed_field(rows.shape.symbol, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class StitchChemicalSideRows(Stage(rows)):
    options = StageOptions(
        name="stitch_chemical_side_rows",
        definition=Definition(
            grain="one row per binding, naming the chemical",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        rows.shape.symbol.append("::").append(rows.shape.chemical),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("PUBCHEM:").append(rows.shape.chemical),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("PUBCHEM"), meaning=Omitted)
