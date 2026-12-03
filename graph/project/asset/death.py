"""The death-domain interactions a curated interactome states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "death"


class Death(Asset):

    options = AssetOptions(
        name="death",
        version="unversioned",
        profile=AssetProfile(
            subject="the death-domain interactions a curated interactome states",
            coverage=(
                "one row per interacting protein pair, with each partner's symbol, "
                "the methods that showed the pair and the references"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated death-domain interactome shipped as a delimited pair "
                "table, one row per protein pair"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "where": "ProteinA <> '' AND ProteinB <> ''",
            },
            members={"death_pairs": "url_alive__deathdomain.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the interacting protein pairs the resource records, one row "
                "per pair with the methods that showed it, so a consumer can follow "
                "what a death-domain protein binds and by which experiment it was "
                "shown.",
                limitations=(
                    Limitation(
                        "The resource states each partner as a symbol; the graph keys "
                        "the edge by the symbol's system and leaves the resolution to "
                        "identity links a consumer states."
                    ),
                    Limitation(
                        "The resource states a list of methods per pair, carried as "
                        "the source's own wording and not resolved onto a vocabulary."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one interacting protein pair, with each partner's "
                    "symbol, the methods and the references."
                ),
            ),
        ),
    )
