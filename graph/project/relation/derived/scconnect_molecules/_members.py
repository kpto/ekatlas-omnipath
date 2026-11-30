"""Project each signalling pair onto its two genes."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.source.scconnect.pairs import ScconnectPairs


rows = ScconnectPairs.row_source()


class LigandRows(Stage(rows)):
    options = StageOptions(
        name="scconnect_ligand_rows",
        definition=Definition(grain="one row per pair, naming the ligand", identity=("molecule_key",)),
    )

    molecule_key = computed_field(rows.shape.ligand_gene_symbol.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("HGNC:").append(rows.shape.ligand_gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class TargetRows(Stage(rows)):
    options = StageOptions(
        name="scconnect_target_rows",
        definition=Definition(grain="one row per pair, naming the target", identity=("molecule_key",)),
    )

    molecule_key = computed_field(rows.shape.target_gene_symbol.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("HGNC:").append(rows.shape.target_gene_symbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)
