"""The intercellular role record: one part a molecule plays across cells."""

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


class IntercellularRoleNode(Node):

    options = NodeOptions(
        name="intercellular_role",
        annotations=(NodeLabel("IntercellularRole"),),
        meaning=Meaning(
            purpose=Purpose(
                "Name one part a molecule plays across cells, so a consumer can read "
                "whether a molecule is a ligand, a receptor, secreted or membrane "
                "bound, and how that role was read.",
                limitations=(
                    Limitation(
                        "A role is a resource's flag for a molecule, not a measured "
                        "location and not a statement about any cell type or tissue."
                    ),
                    Limitation(
                        "The record states no category, scope or causality the source "
                        "does not state; the aspect is the graph's own reading of the "
                        "flag."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The role is identified by the molecule it is flagged for and the "
                    "category the source states."
                ),
            ),
        ),
    )

    category: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The role the source flags for the molecule."),),
        ),
    )

    aspect: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The graph's reading of the role: locational if the source's flag "
                    "says where a molecule is, functional if it says what the molecule "
                    "does."
                ),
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
