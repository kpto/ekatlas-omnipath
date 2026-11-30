"""The directed regulations the resource states, one row per pair and direction."""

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

from project.relation.source.trrust.tf_targets import TrrustTargets


rows = TrrustTargets.row_source()


class TrrustPairKey(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    sign: Selection[str]


pairs = rows.group_by(
    keys=TrrustPairKey,
    by=lambda row: {
        "left_key": value_expression("HGNC:")
        .append(row.regulator.alter_rows().drop_null()),
        "right_key": value_expression("HGNC:")
        .append(row.target.alter_rows().drop_null()),
        "sign": row.direction.alter_rows().drop_null(),
    },
)

pair_key = pairs.shape.by


class TrrustRegulations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="trrust_regulations",
        contract=Contract(
            definition=Definition(
                grain="one row per regulator, target and stated direction",
                identity=("left_key", "right_key", "sign", "asserted_by"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the directed regulations the resource states, one row per "
                    "pair and direction, so a consumer can follow a regulation and see "
                    "which way the source says it runs.",
                    limitations=(
                        Limitation(
                            "A pair the resource states in both directions supplies two "
                            "rows, because the resource states two claims rather than "
                            "one."
                        ),
                        Limitation(
                            "A pair the resource repeats across publications supplies "
                            "one row, so the row does not say what evidence supports it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one regulator, target and direction the resource "
                        "states."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        pair_key.extract(lambda key: key.left_key),
        definition=FieldDefinition("The regulator's gene symbol, with its system."),
        meaning=Omitted,
    )
    right_key = computed_field(
        pair_key.extract(lambda key: key.right_key),
        definition=FieldDefinition("The target gene's symbol, with its system."),
        meaning=Omitted,
    )
    sign = computed_field(
        pair_key.extract(lambda key: key.sign),
        definition=FieldDefinition("The direction the resource states, in its words."),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("TRRUST"),
        definition=FieldDefinition("The resource that states the regulation."),
        meaning=Omitted,
    )
