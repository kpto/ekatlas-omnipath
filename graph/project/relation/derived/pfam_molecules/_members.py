"""Project each protein-domain pair onto the protein."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.derived.pfam_annotations.relation import PfamAnnotations


rows = PfamAnnotations.row_source()


class ProteinRows(Stage(rows)):
    options = StageOptions(
        name="pfam_protein_rows",
        definition=Definition(grain="one row per pair, naming the protein", identity=("protein_key",)),
    )

    protein_key = computed_field(rows.shape.accession, meaning=Omitted)
    symbol = computed_field(value_expression("UNIPROT:").append(rows.shape.accession), meaning=Omitted)
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
