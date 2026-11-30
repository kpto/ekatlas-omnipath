"""The consensus record: one pair of genes and how many sources assert it."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeLabel,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class InteractionConsensusNode(Node):

    options = NodeOptions(
        name="interaction_consensus",
        annotations=(NodeLabel("InteractionConsensus"),),
        meaning=Meaning(
            purpose=Purpose(
                "Name one pair of genes and how many distinct sources assert that they "
                "interact, so a consumer can weigh a pair by the support behind it.",
                limitations=(
                    Limitation(
                        "The record states support by count, not a confidence, and not "
                        "a mechanism or a direction."
                    ),
                ),
            ),
            claims=(
                Claim("The record is identified by the unordered pair of genes."),
            ),
        ),
    )

    supporting_sources: PropertySlot[int | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The number of distinct sources that assert the pair."),
            ),
        ),
    )

    inferred: PropertySlot[bool | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "Whether the graph derived this record's content rather than "
                    "reading it from the source."
                ),
            ),
        ),
    )
