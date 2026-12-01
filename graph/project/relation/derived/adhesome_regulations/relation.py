"""The activation and inhibition pairs the resource states, one row per pair."""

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
    any_of,
    computed_field,
    value_expression,
)

from project.relation.source.adhesome.interactions import AdhesomeInteractions


rows = AdhesomeInteractions.row_source().where(
    lambda row: any_of(
        row.type.default_to("").equals("Activation"),
        row.type.default_to("").equals("Inhibition"),
        row.type.default_to("").equals("inhibition"),
    )
)


class AdhesomeRegulationKey(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    sign: Selection[str]


pairs = rows.group_by(
    keys=AdhesomeRegulationKey,
    by=lambda row: {
        "left_key": value_expression("HGNC:")
        .append(row.source.alter_rows().drop_null()),
        "right_key": value_expression("HGNC:")
        .append(row.target.alter_rows().drop_null()),
        "sign": row.type.alter_rows().drop_null(),
    },
)

pair_key = pairs.shape.by


class AdhesomeRegulations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="adhesome_regulations",
        contract=Contract(
            definition=Definition(
                grain="one row per source, target and stated mechanism",
                identity=("left_key", "right_key", "sign", "asserted_by"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pairs the resource states as activating or inhibiting, "
                    "one row per pair and mechanism, so a consumer can follow which way "
                    "the resource says the regulation runs.",
                    limitations=(
                        Limitation(
                            "A pair the resource repeats across publications supplies "
                            "one row, so the row does not say what evidence supports it."
                        ),
                        Limitation(
                            "The mechanism word is the resource's own and keeps the case "
                            "it writes; the edge carries no reference and no attributed "
                            "database."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one source, target and mechanism the resource "
                        "states."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        pair_key.extract(lambda key: key.left_key),
        definition=FieldDefinition("The regulating protein, with its system."),
        meaning=Omitted,
    )
    right_key = computed_field(
        pair_key.extract(lambda key: key.right_key),
        definition=FieldDefinition("The regulated protein, with its system."),
        meaning=Omitted,
    )
    sign = computed_field(
        pair_key.extract(lambda key: key.sign),
        definition=FieldDefinition("The mechanism the resource states, in its words."),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("Adhesome"),
        definition=FieldDefinition("The resource that states the regulation."),
        meaning=Omitted,
    )
