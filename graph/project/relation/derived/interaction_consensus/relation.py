"""One row per unordered pair with the number of sources that assert it."""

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
    computed_field,
    value_expression,
)

from project.modules.pair_support import pair_support
from project.relation.derived.interaction_assertions.relation import (
    InteractionAssertions,
)


support = pair_support(InteractionAssertions.row_source())


class InteractionConsensus(DerivedRelation(support)):
    options = DerivedRelationOptions(
        name="interaction_consensus",
        contract=Contract(
            definition=Definition(
                grain="one row per unordered pair",
                identity=("left_key", "right_key"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read how many distinct sources assert each pair, so a consumer "
                    "can weigh a pair by the support behind it.",
                    limitations=(
                        Limitation(
                            "The count is the number of asserting sources, not a "
                            "confidence: two sources that re-export one curation count "
                            "as two."
                        ),
                        Limitation(
                            "A pair no source states is absent; absence is not evidence "
                            "that the pair does not interact."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one unordered pair and the number of distinct "
                        "sources that assert it."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        support.shape.left_key,
        definition=FieldDefinition("One gene of the pair, in the HGNC system."),
        meaning=Omitted,
    )
    right_key = computed_field(
        support.shape.right_key,
        definition=FieldDefinition("The other gene of the pair."),
        meaning=Omitted,
    )
    supporting_sources = computed_field(
        support.shape.supporting_sources,
        definition=FieldDefinition(
            "The number of distinct sources that assert the pair."
        ),
        meaning=Omitted,
    )

    inferred = computed_field(
        value_expression(True),
        definition=FieldDefinition(
            "Whether the graph derived this row's content rather than reading it."
        ),
        meaning=Omitted,
    )
