"""The pairs the screen found to bind, keyed by the two proteins' gene names."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    Selection,
    Shape,
    computed_field,
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.relation.source.wojtowicz2020.pairs import WojtowiczRows


# The screen states a binding call per pair; the graph reads the pairs it calls
# bound in both orientations.
rows = WojtowiczRows.row_source().where(
    lambda row: row.binding_bothorientations.default_to("").equals("yes")
)


class WojtowiczKey(Shape):
    left_gene: Selection[str]
    right_gene: Selection[str]


# A partner that is a construct rather than a gene name does not match the
# symbol shape, so its captured name is null and group_by drops the row.
pairs = rows.group_by(
    keys=WojtowiczKey,
    by=lambda row: {
        "left_gene": regex_capture(
            row.prey_gene_name.alter_rows().drop_null(),
            value_expression("^([A-Za-z][A-Za-z0-9_.-]*)$"),
        ),
        "right_gene": regex_capture(
            row.bait_gene_name.alter_rows().drop_null(),
            value_expression("^([A-Za-z][A-Za-z0-9_.-]*)$"),
        ),
    },
)

pair_key = pairs.shape.by


class WojtowiczInteractions(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="wojtowicz_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per pair the screen found to bind",
                identity=("left_symbol", "right_symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pairs the screen found to bind, keyed by the two proteins' "
                    "gene names, so a consumer can follow what a screen found to bind.",
                    limitations=(
                        Limitation(
                            "The graph reads the screen's binding call and its gene "
                            "names; a partner stated as a construct is not a gene and is "
                            "not read."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one pair the screen found to bind in both "
                        "orientations."
                    ),
                ),
            ),
        ),
    )

    left_symbol = computed_field(
        value_expression("HGNC:").append(pair_key.extract(lambda key: key.left_gene)),
        definition=FieldDefinition("The first protein's gene name with its system."),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        value_expression("HGNC:").append(pair_key.extract(lambda key: key.right_gene)),
        definition=FieldDefinition("The second protein's gene name with its system."),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("Wojtowicz 2020"),
        definition=FieldDefinition("The screen that states the pair."),
        meaning=Omitted,
    )
