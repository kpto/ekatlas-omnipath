"""The integrated interactome's pairs, keyed by the two gene symbols."""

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
    all_of,
    computed_field,
    value_expression,
)

from project.relation.source.inweb.pairs import InwebRows


# A row is read when both sides state a symbol.
rows = InwebRows.row_source().where(
    lambda row: all_of(
        row.gene1.default_to("").equals("").not_(),
        row.gene2.default_to("").equals("").not_(),
    )
)


class InwebKey(Shape):
    left_symbol: Selection[str]
    right_symbol: Selection[str]
    asserted_by: Selection[str]


# A pair may be stated for more than one contributing set; the graph keeps one
# row per pair and set.
pairs = rows.group_by(
    keys=InwebKey,
    by=lambda row: {
        "left_symbol": value_expression("HGNC:").append(row.gene1.default_to("")),
        "right_symbol": value_expression("HGNC:").append(row.gene2.default_to("")),
        "asserted_by": row.source.default_to(""),
    },
)

pair_key = pairs.shape.by


class InwebPairs(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="inweb_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per gene pair and contributing set",
                identity=("left_symbol", "right_symbol", "asserted_by"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interactions the integrated resource records, keyed by "
                    "the two genes' symbols, so a consumer can follow what binds what.",
                    limitations=(
                        Limitation(
                            "A pair is the resource's integrated claim for a set; it "
                            "states no direction and no method."
                        ),
                        Limitation(
                            "A pair the resource records for two sets yields two rows, "
                            "because the sets are two claims."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene pair and the contributing set the resource "
                        "records."
                    ),
                ),
            ),
        ),
    )

    left_symbol = computed_field(
        pair_key.extract(lambda key: key.left_symbol),
        definition=FieldDefinition("The first gene's symbol with its system."),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        pair_key.extract(lambda key: key.right_symbol),
        definition=FieldDefinition("The second gene's symbol with its system."),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        pair_key.extract(lambda key: key.asserted_by),
        definition=FieldDefinition(
            "The contributing set the resource attributes the pair to, or the empty "
            "string where the resource names none.",
        ),
        meaning=Omitted,
    )
