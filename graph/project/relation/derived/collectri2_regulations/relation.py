"""The merged regulome, one row per factor and target."""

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

from project.relation.source.collectri2.regulons import CollecTri2Rows


rows = CollecTri2Rows.row_source()


class CollecTri2Key(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    sign: Selection[str]
    tf_type: Selection[str]


pairs = rows.group_by(
    keys=CollecTri2Key,
    by=lambda row: {
        "left_key": value_expression("HGNC:").append(row.source.default_to("")),
        "right_key": value_expression("HGNC:").append(row.target.default_to("")),
        # The resource states the sign as a signed number; the graph reads the
        # sign as the two words the number denotes.
        "sign": row.weight.default_to("")
        .replace("-1", "repression")
        .replace("1", "activation"),
        "tf_type": row.tf_type.default_to(""),
    },
)

pair_key = pairs.shape.by


class CollecTri2Regulations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="collectri2_regulations",
        contract=Contract(
            definition=Definition(
                grain="one row per factor and target the merged resource states",
                identity=("left_key", "right_key", "asserted_by"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the merged regulations, one row per factor and target, so a "
                    "consumer can follow a regulation and read which way the resource "
                    "says it runs.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own merge of several sets; the "
                            "relation carries the sign and the factor's category."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one factor and target the merged resource states, "
                        "with the sign and category."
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
            "The sign of regulation as a word: activation or repression.",
            null_meaning="The row states no sign for the pair.",
        ),
        meaning=Omitted,
    )
    tf_type = computed_field(
        pair_key.extract(lambda key: key.tf_type),
        definition=FieldDefinition(
            "The factor's category as the resource states it.",
            null_meaning="The row states no category.",
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("CollecTRI2"),
        definition=FieldDefinition("The resource that states the regulation."),
        meaning=Omitted,
    )
