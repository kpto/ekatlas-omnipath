"""The regulations the resource states, one row per factor, microRNA and effect."""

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

from project.relation.source.transmir.pairs import TransmirPairs


rows = TransmirPairs.row_source()


class TransmirPairKey(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    sign: Selection[str]


pairs = rows.group_by(
    keys=TransmirPairKey,
    by=lambda row: {
        "left_key": value_expression("HGNC:")
        .append(row.tf_symbol.alter_rows().drop_null()),
        "right_key": value_expression("MIRNA:")
        .append(row.mirna_symbol.alter_rows().drop_null()),
        "sign": row.action_mode.alter_rows().drop_null(),
    },
)

pair_key = pairs.shape.by


class TransmirRegulations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="transmir_regulations",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per transcription factor, microRNA and stated effect"
                ),
                identity=("left_key", "right_key", "sign", "asserted_by"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the transcription factor to microRNA regulations the "
                    "resource states, one row per pair and effect, so a consumer can "
                    "follow a regulation from the factor to the microRNA and see "
                    "which way the resource says it runs.",
                    limitations=(
                        Limitation(
                            "A pair the resource repeats across publications supplies "
                            "one row, so the row does not say what evidence supports "
                            "it."
                        ),
                        Limitation(
                            "The microRNA is keyed by the name this resource writes, "
                            "so another resource that spells the same microRNA "
                            "differently supplies a separate molecule."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one transcription factor, microRNA and effect the "
                        "resource states."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        pair_key.extract(lambda key: key.left_key),
        definition=FieldDefinition(
            "The transcription factor's gene symbol, with its system."
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        pair_key.extract(lambda key: key.right_key),
        definition=FieldDefinition(
            "The microRNA's name, with the naming system."
        ),
        meaning=Omitted,
    )
    sign = computed_field(
        pair_key.extract(lambda key: key.sign),
        definition=FieldDefinition("The effect the resource states, in its words."),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("TransmiR"),
        definition=FieldDefinition("The resource that states the regulation."),
        meaning=Omitted,
    )
