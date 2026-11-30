"""The transcription factor and target pairs the resource states, one row each."""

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

from project.relation.source.htri.regulations import HtriRegulations


rows = HtriRegulations.row_source()


class RegulationPairKey(Shape):
    left_key: Selection[str]
    right_key: Selection[str]


pairs = rows.group_by(
    keys=RegulationPairKey,
    by=lambda row: {
        "left_key": value_expression("HGNC:")
        .append(row.symbol_tf.alter_rows().drop_null()),
        "right_key": value_expression("HGNC:")
        .append(row.symbol_tg.alter_rows().drop_null()),
    },
)

pair_key = pairs.shape.by


class RegulationPairs(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="regulation_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per transcription factor and target gene the resource states",
                identity=("left_key", "right_key", "asserted_by"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the transcription factor and target gene pairs the resource "
                    "states, one row each, so a consumer can follow a regulation from "
                    "the regulating molecule.",
                    limitations=(
                        Limitation(
                            "A pair appears once however many techniques and "
                            "publications the resource records for it, so the row does "
                            "not say how strongly the pair is supported."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one transcription factor and target gene pair the "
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
        definition=FieldDefinition("The target gene's symbol, with its system."),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("HTRIdb"),
        definition=FieldDefinition("The resource that states the pair."),
        meaning=Omitted,
    )
