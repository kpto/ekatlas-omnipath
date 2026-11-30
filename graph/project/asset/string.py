"""The consolidated protein interaction asset, human physical links."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "string"


class String(Asset):

    options = AssetOptions(
        name="string",
        version="unversioned",
        profile=AssetProfile(
            subject="physical interaction evidence between proteins",
            coverage=(
                "human protein pairs the resource scores from experiments, databases "
                "and text, with each evidence channel and the combined score"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a consolidated resource, one row per protein pair and evidence "
                "channel"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": " ",
                # The file is the human slice; the declared scope states it.
                "where": (
                    "protein1 LIKE '9606.%' AND protein2 LIKE '9606.%'"
                ),
            },
            members={
                "physical_links": (
                    "physical_9606__9606.protein.physical.links.detailed.v12.0.txt.gz"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein pairs a consolidated resource scores as physically "
                "interacting, so the interaction layer can count the largest evidence "
                "set in the catalogue.",
                limitations=(
                    Limitation(
                        "A row states a pair and the evidence channels behind its score; "
                        "the graph reads the pair only, so the score and the channels "
                        "are not carried."
                    ),
                    Limitation(
                        "The resource's score is a prediction assembled from several "
                        "channels, not a curated observation, and a pair it does not "
                        "state is not evidence of absence."
                    ),
                    Limitation(
                        "The file names proteins by Ensembl protein identifier, a system "
                        "the graph does not key molecules by; the graph reads a pair "
                        "only where the identifier table resolves both sides onto a gene "
                        "the identity relation resolves onto a symbol."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one protein pair and the evidence the resource records "
                    "for it."
                ),
            ),
        ),
    )
