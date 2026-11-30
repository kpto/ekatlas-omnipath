"""The curated pathway membership asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "netpath_pw"


class Netpath(Asset):

    options = AssetOptions(
        name="netpath",
        version="unversioned",
        profile=AssetProfile(
            subject="curated pathway membership",
            coverage=(
                "human pathways and the molecules a curated resource places in "
                "each one"
            ),
            authority=AssetAuthority.PRIMARY,
            basis="a curated pathway resource, one row per pathway and molecule",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t"},
            members={"membership": "url_rescued__netpath-pathways.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the pathways a curated resource states and the molecules it "
                "places in each one.",
                limitations=(
                    Limitation(
                        "The rows state a pathway by name only, with no pathway "
                        "identifier, so the name is the only key they carry."
                    ),
                    Limitation(
                        "Membership is a curator's placement of a molecule in a "
                        "pathway, not a mechanism, a complex or a reaction."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one molecule the resource places in one pathway."),
            ),
        ),
    )
