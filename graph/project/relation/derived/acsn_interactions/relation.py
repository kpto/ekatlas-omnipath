"""The interaction map's pairs, with each entity name read as its members."""

from typing import cast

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

from project.relation.derived.acsn_interactions._stage import AcsnSecondRows


rows = AcsnSecondRows.row_source().where(
    lambda row: all_of(
        cast(Selection[str], row.member_a).equals("").not_(),
        cast(Selection[str], row.member_b).equals("").not_(),
        cast(Selection[str], row.interaction_type).equals("").not_(),
    )
)


class AcsnKey(Shape):
    left_symbol: Selection[str]
    right_symbol: Selection[str]
    interaction_kind: Selection[str]


# A pair may be stated by several rows; the graph keeps one per pair and type.
pairs = rows.group_by(
    keys=AcsnKey,
    by=lambda row: {
        "left_symbol": value_expression("HGNC:").append(
            cast(Selection[str], row.member_a)
        ),
        "right_symbol": value_expression("HGNC:").append(
            cast(Selection[str], row.member_b)
        ),
        "interaction_kind": cast(Selection[str], row.interaction_type),
    },
)

pair_key = pairs.shape.by


class AcsnInteractions(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="acsn_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per gene pair and interaction type",
                identity=("left_symbol", "right_symbol", "interaction_kind"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pairs a curated map relates, with each entity name read as "
                    "the genes it stands for, so a consumer can follow what acts on what.",
                    limitations=(
                        Limitation(
                            "The map relates entity names, many of them families; the "
                            "graph states the pair against each member, which is a weaker "
                            "claim than the map's."
                        ),
                        Limitation(
                            "The pair is stated in the order the map writes it; the "
                            "interaction type is the map's own."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one pair of member genes and the interaction type the "
                        "map states for the names they stand for."
                    ),
                ),
            ),
        ),
    )

    left_symbol = computed_field(
        pair_key.extract(lambda key: key.left_symbol),
        definition=FieldDefinition("The first member's symbol with its system."),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        pair_key.extract(lambda key: key.right_symbol),
        definition=FieldDefinition("The second member's symbol with its system."),
        meaning=Omitted,
    )
    interaction_kind = computed_field(
        pair_key.extract(lambda key: key.interaction_kind),
        definition=FieldDefinition("The interaction type the map states."),
        meaning=Omitted,
    )
