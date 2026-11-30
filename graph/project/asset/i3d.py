"""The structure-derived interaction asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "i3d_human"


class I3d(Asset):

    options = AssetOptions(
        name="i3d",
        version="unversioned",
        profile=AssetProfile(
            subject="interactions derived from structures",
            coverage="human protein pairs observed together in a structure, with the entry and the evidence kind",
            authority=AssetAuthority.DERIVED,
            basis="a structure-derived resource, one row per protein pair and entry",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            # The file's own header names end in digits, which a declaration
            # cannot use as attributes, so the header is skipped and the declared
            # columns are fixed by position.
            properties={"delimiter": "\t", "header": "false", "skip": "1"},
            members={"structure_interactions": "url__interactions.dat"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein pairs a structure-derived resource states, so the interaction layer can count a source that derives its pairs from structures.",
                limitations=(
                    Limitation(
                        "A pair is derived from molecules observed in one entry, which is not evidence that they interact in a cell."
                    ),
                    Limitation(
                        "The row states an evidence kind and an entry; the graph reads the pair, the kind and the entry, not the ranks, the residue ranges or the interface."
                    ),
                ),
            ),
            claims=(Claim("One row is one protein pair and the entry it was derived from."),),
        ),
    )
