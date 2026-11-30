"""Project each protein-family pair onto the protein."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.derived.interpro_pairs.relation import InterproPairs


rows = InterproPairs.row_source()


class ProteinRows(Stage(rows)):
    options = StageOptions(
        name="interpro_protein_rows",
        definition=Definition(grain="one row per pair, naming the protein", identity=("protein_key",)),
    )

    protein_key = computed_field(rows.shape.accession, meaning=Omitted)
    symbol = computed_field(value_expression("UNIPROT:").append(rows.shape.accession), meaning=Omitted)
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
