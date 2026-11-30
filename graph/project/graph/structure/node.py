"""The structure record: one experimental structure chain."""

from ekatlas import (
    Claim, Limitation, Meaning, Node, NodeLabel, NodeOptions, PropertySlot,
    Purpose, property,
)


class StructureNode(Node):

    options = NodeOptions(
        name="structure",
        annotations=(NodeLabel("Structure"),),
        meaning=Meaning(
            purpose=Purpose(
                "Name one experimental structure chain, so a consumer can follow a molecule to the structures it was observed in.",
                limitations=(
                    Limitation("A structure is an experiment's entry, not a state of the molecule in any cell."),
                ),
            ),
            claims=(Claim("The structure is identified by its entry identifier and chain."),),
        ),
    )

    pdb_id: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The structure entry's identifier."),)),
    )

    chain: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The chain identifier within the entry."),)),
    )
