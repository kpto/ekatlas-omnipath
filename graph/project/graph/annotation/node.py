"""The annotation record: one thing a source asserts about a molecule."""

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


class AnnotationNode(Node):

    options = NodeOptions(
        name="annotation",
        annotations=(NodeLabel("Annotation"),),
        meaning=Meaning(
            purpose=Purpose(
                "Name one thing a source asserts about a molecule, so a consumer can "
                "read what is known about a molecule beyond the relations it takes "
                "part in.",
                limitations=(
                    Limitation(
                        "An annotation is a source's assertion about a molecule, not a "
                        "property measured in any cell, tissue or condition."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "The annotation is identified by the molecule it is about, the "
                    "thing asserted and the source that asserts it."
                ),
            ),
        ),
    )

    label: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The kind of assertion the source makes about the molecule."),
            ),
        ),
    )

    value: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("What the source states about the molecule."),),
        ),
    )

    source: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim("The curation or resource the annotation came from."),
            ),
        ),
    )

    term: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(
                Claim(
                    "The vocabulary identifier the annotation's value is stated in, so "
                    "a consumer can read what the statement means."
                ),
            ),
        ),
    )
