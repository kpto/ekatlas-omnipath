"""The binding pairs the resource states, one row per pair and publication."""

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

from project.relation.source.adhesome.interactions import AdhesomeInteractions


rows = AdhesomeInteractions.row_source().where(
    lambda row: row.type.default_to("").equals("Binding")
)


class AdhesomePairKey(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    attributed_to: Selection[str]
    pmid: Selection[str]


pairs = rows.group_by(
    keys=AdhesomePairKey,
    by=lambda row: {
        "left_key": value_expression("HGNC:")
        .append(row.source.alter_rows().drop_null()),
        "right_key": value_expression("HGNC:")
        .append(row.target.alter_rows().drop_null()),
        "attributed_to": row.data_source.alter_rows().drop_null(),
        "pmid": row.pmid.alter_rows().drop_null(),
    },
)

pair_key = pairs.shape.by


class AdhesomePairs(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="adhesome_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per binding pair, attributed database and publication",
                identity=("left_key", "right_key", "attributed_to", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pairs the resource states as binding, one row per pair, "
                    "attributed database and publication, so the interaction layer can "
                    "count the resource.",
                    limitations=(
                        Limitation(
                            "The resource states the pair with an effect code that the "
                            "interaction edge does not carry, because a binding is "
                            "unsigned."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one pair the resource records as binding, as one "
                        "attributed database reports it in one publication."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        pair_key.extract(lambda key: key.left_key),
        definition=FieldDefinition("One protein of the pair, with its system."),
        meaning=Omitted,
    )
    right_key = computed_field(
        pair_key.extract(lambda key: key.right_key),
        definition=FieldDefinition("The other protein of the pair, with its system."),
        meaning=Omitted,
    )
    attributed_to = computed_field(
        pair_key.extract(lambda key: key.attributed_to),
        definition=FieldDefinition(
            "The database the resource attributes the row to."
        ),
        meaning=Omitted,
    )
    pmid = computed_field(
        pair_key.extract(lambda key: key.pmid),
        definition=FieldDefinition("The publication the row cites."),
        meaning=Omitted,
    )
