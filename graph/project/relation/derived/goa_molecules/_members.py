"""Project each annotation onto the protein it is about."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.derived.goa_pairs.relation import GoaPairs


rows = GoaPairs.row_source()


class GoaProteinRows(Stage(rows)):
    options = StageOptions(
        name="goa_protein_rows",
        definition=Definition(grain="one row per annotation, naming the protein", identity=("protein_key",)),
    )

    protein_key = computed_field(rows.shape.accession, meaning=Omitted)
    symbol = computed_field(
        value_expression("UNIPROT:").append(rows.shape.accession), meaning=Omitted
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
