"""Expand each complex row to one row per subunit it lists."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.split_text import split_text
from project.relation.source.corum.complexes import CorumComplexes


complexes = CorumComplexes.row_source()


class ComplexSubunitRows(Stage(complexes)):
    options = StageOptions(
        name="complex_subunit_rows",
        definition=Definition(
            grain="one row per complex and listed subunit",
            identity=("complex_key", "member_accession"),
        ),
    )

    complex_key = computed_field(
        complexes.shape.complexid.alter_rows().drop_null(), meaning=Omitted
    )
    member_accession = computed_field(
        split_text(
            complexes.shape.subunits_uniprot_ids.alter_rows().drop_null(),
            value_expression(";"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )
    complex_name = computed_field(complexes.shape.complexname, meaning=Omitted)
    reference = computed_field(complexes.shape.pubmed_id, meaning=Omitted)
