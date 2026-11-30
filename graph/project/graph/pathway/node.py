"""The pathway record: one pathway a source states."""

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


class PathwayNode(Node):

    options = NodeOptions(
        name="pathway",
        annotations=(NodeLabel("Pathway"),),
        meaning=Meaning(
            purpose=Purpose(
                "Name one pathway a source states, so a consumer can read which "
                "molecules the source places together and follow from a molecule to "
                "the processes it takes part in.",
                limitations=(
                    Limitation(
                        "A pathway here is a curated grouping of molecules, not a "
                        "reaction scheme, an ordering or a mechanism."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The pathway is identified by the name the source states, because "
                    "the source states no pathway identifier."
                ),
            ),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The pathway's name as the source writes it; the display name, "
                    "which is also the record's key because the source states no "
                    "identifier."
                ),
            ),
        ),
    )
