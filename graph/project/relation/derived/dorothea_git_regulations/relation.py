"""The full regulon, one row per factor, target and mode."""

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

from project.relation.source.dorothea_git.regulons import DorotheaGitRows


rows = DorotheaGitRows.row_source()


class DorotheaGitKey(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    sign: Selection[str]
    confidence: Selection[str]


pairs = rows.group_by(
    keys=DorotheaGitKey,
    by=lambda row: {
        "left_key": value_expression("HGNC:").append(row.tf.default_to("")),
        "right_key": value_expression("HGNC:").append(row.target.default_to("")),
        # The resource states its mode as a signed number; the graph reads the
        # sign as the words the number denotes, and no mode as unstated.
        "sign": row.mor.default_to("")
        .replace("-1.0", "repression")
        .replace("1.0", "activation")
        .replace("0.0", "unstated"),
        "confidence": row.confidence.default_to(""),
    },
)

pair_key = pairs.shape.by


class DorotheaGitRegulations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="dorothea_git_regulations",
        contract=Contract(
            definition=Definition(
                grain="one row per transcription factor, target gene, mode and confidence",
                identity=("left_key", "right_key", "sign", "confidence"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the regulations the resource states, one row per factor and "
                    "target, so a consumer can follow a regulation and read which way "
                    "the resource says it runs.",
                    limitations=(
                        Limitation(
                            "The resource states one mode per pair; a pair it states "
                            "with no mode is carried as unstated."
                        ),
                        Limitation(
                            "The confidence is the resource's own letter and is carried "
                            "on the relation but not on the edge."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one factor, target and mode the resource states."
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
            "The mode of regulation as a word: activation, repression or unstated.",
        ),
        meaning=Omitted,
    )
    confidence = computed_field(
        pair_key.extract(lambda key: key.confidence),
        definition=FieldDefinition(
            "The resource's confidence letter for the pair.",
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("DoRothEA"),
        definition=FieldDefinition("The resource that states the regulation."),
        meaning=Omitted,
    )
