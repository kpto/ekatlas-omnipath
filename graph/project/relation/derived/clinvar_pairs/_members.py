"""Project each variant row onto the gene and condition it names."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.expression.regex_capture import regex_capture
from project.relation.source.clinvar.variants import ClinVarVariants


_MONDO = value_expression("(MONDO:[0-9]+)")

rows = ClinVarVariants.row_source()


class ClinVarPairRows(Stage(rows)):
    options = StageOptions(
        name="clinvar_pair_rows",
        definition=Definition(
            grain="one row per variant, naming the gene and the condition identifier",
            identity=("pair_key",),
        ),
    )

    pair_key = computed_field(
        rows.shape.alleleid.alter_rows().drop_null(),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        rows.shape.genesymbol.alter_rows().drop_null(), meaning=Omitted
    )
    mondo_id = computed_field(
        regex_capture(rows.shape.phenotypeids.alter_rows().drop_null(), _MONDO),
        meaning=Omitted,
    )
