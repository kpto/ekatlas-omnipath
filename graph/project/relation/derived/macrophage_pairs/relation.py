"""The binding pairs the map records, one row per pair."""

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
from project.relation.source.macrophage.interactions import MacrophageRows


rows = MacrophageRows.row_source()


class MacrophageKey(Shape):
    left_gene: Selection[str]
    right_gene: Selection[str]
    interaction_kind: Selection[str]
    reference: Selection[str]


# A partner cell that states a complex or a family does not match a gene symbol,
# so its captured name is null and group_by drops the row.
pairs = rows.group_by(
    keys=MacrophageKey,
    by=lambda row: {
        "left_gene": regex_capture(
            row.gene_a.alter_rows().drop_null(),
            value_expression("^\\s*([A-Za-z0-9][A-Za-z0-9_.-]*)\\s*$"),
        ),
        "right_gene": regex_capture(
            row.gene_b.alter_rows().drop_null(),
            value_expression("^\\s*([A-Za-z0-9][A-Za-z0-9_.-]*)\\s*$"),
        ),
        "interaction_kind": row.interaction_type.default_to(""),
        "reference": row.pubmed_id.default_to(""),
    },
)

pair_key = pairs.shape.by


class MacrophagePairs(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="macrophage_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per binding pair, kind and reference",
                identity=(
                    "left_symbol",
                    "right_symbol",
                    "interaction_kind",
                    "reference",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the binding interactions the map records, keyed by the two "
                    "genes' symbols, so a consumer can follow what binds what.",
                    limitations=(
                        Limitation(
                            "A partner stated as a complex or a family is not read."
                        ),
                        Limitation(
                            "The map records the pair with a location and a method and "
                            "no direction."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one binding pair the map records, with kind and reference."),
                ),
            ),
        ),
    )

    left_symbol = computed_field(
        value_expression("HGNC:").append(
            pair_key.extract(lambda key: key.left_gene)
        ),
        definition=FieldDefinition("The first partner's symbol with its system."),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        value_expression("HGNC:").append(
            pair_key.extract(lambda key: key.right_gene)
        ),
        definition=FieldDefinition("The second partner's symbol with its system."),
        meaning=Omitted,
    )
    interaction_kind = computed_field(
        pair_key.extract(lambda key: key.interaction_kind),
        definition=FieldDefinition("The kind the map states."),
        meaning=Omitted,
    )
    reference = computed_field(
        pair_key.extract(lambda key: key.reference),
        definition=FieldDefinition(
            "The publication the map cites, or the empty string where it cites none.",
        ),
        meaning=Omitted,
    )
