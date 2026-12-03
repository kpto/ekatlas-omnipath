"""The regulons the resource states, one row per factor and target."""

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

from project.relation.source.dorothea.regulons import DorotheaRows


rows = DorotheaRows.row_source()


class DorotheaKey(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    sign: Selection[str]
    confidence: Selection[str]


pairs = rows.group_by(
    keys=DorotheaKey,
    by=lambda row: {
        "left_key": value_expression("HGNC:").append(row.tf.default_to("")),
        "right_key": value_expression("HGNC:").append(row.target.default_to("")),
        # The resource states its mode as a signed number; the graph reads the
        # sign as the two words the number denotes.
        "sign": row.mor.default_to("")
        .replace("-1.0", "repression")
        .replace("1.0", "activation"),
        "confidence": row.confidence.default_to(""),
    },
)

pair_key = pairs.shape.by


class DorotheaRegulations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="dorothea_regulations",
        contract=Contract(
            definition=Definition(
                grain="one row per transcription factor and target gene",
                identity=("left_key", "right_key", "asserted_by"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the regulations the resource states, one row per factor and "
                    "target, so a consumer can follow a regulation and read which way "
                    "the resource says it runs.",
                    limitations=(
                        Limitation(
                            "The resource states one mode per pair; the graph carries "
                            "it as the contribution the factor's target sees."
                        ),
                        Limitation(
                            "The confidence is the resource's own letter and is carried "
                            "on the relation but not on the edge."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one factor and target the resource states, with the "
                        "mode and confidence."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        pair_key.extract(lambda key: key.left_key),
        definition=FieldDefinition("The factor's gene symbol, with its system."),
        meaning=Omitted,
    )
    right_key = computed_field(
        pair_key.extract(lambda key: key.right_key),
        definition=FieldDefinition("The target gene's symbol, with its system."),
        meaning=Omitted,
    )
    sign = computed_field(
        pair_key.extract(lambda key: key.sign),
        definition=FieldDefinition(
            "The mode of regulation as a word: activation or repression.",
            null_meaning="The resource states no mode for the pair.",
        ),
        meaning=Omitted,
    )
    confidence = computed_field(
        pair_key.extract(lambda key: key.confidence),
        definition=FieldDefinition(
            "The resource's confidence letter for the pair.",
            null_meaning="The resource states no confidence.",
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("DoRothEA"),
        definition=FieldDefinition("The resource that states the regulation."),
        meaning=Omitted,
    )
