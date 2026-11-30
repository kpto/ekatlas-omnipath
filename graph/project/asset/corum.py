"""The curated complex asset: complexes and the subunits each one lists."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "corum"


class Corum(Asset):

    options = AssetOptions(
        name="corum",
        version="unversioned",
        profile=AssetProfile(
            subject="curated protein complexes and their subunits",
            coverage="human, mouse and rat complexes with the subunits each one lists",
            authority=AssetAuthority.PRIMARY,
            basis="a curated complex resource, one row per complex",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "member": "allComplexes.txt",
            },
            members={"complexes": "url_rescued__CORUM_allComplexes.txt.zip"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the complexes a curated resource states, with the subunits each "
                "one lists and the reference behind it.",
                limitations=(
                    Limitation(
                        "The subunits are a list inside one column; the graph splits it "
                        "by a declared operation, so the list's stated order is not "
                        "membership order or stoichiometry."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one complex the source states, with the reference and "
                    "the purification method the source records."
                ),
            ),
        ),
    )
