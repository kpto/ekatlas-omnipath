"""The subcellular compartments a localization resource states for a protein."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "compartments"


class Compartments(Asset):

    options = AssetOptions(
        name="compartments",
        version="unversioned",
        profile=AssetProfile(
            subject=(
                "the subcellular compartments a localization resource states for a "
                "protein"
            ),
            coverage=(
                "one row per protein and vocabulary term the resource integrates, "
                "with the term's name and the resource's confidence score"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a localization resource shipped as one delimited table per organism, "
                "one row per protein and term with no header"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file states no header; the five fields are fixed by their
                # position on each row.
                "header": "false",
            },
            members={
                "compartments_human_rows": (
                    "human_integrated__human_compartment_integrated_full.tsv"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the compartments the resource states, one row per protein and "
                "term with the confidence it integrates, so a consumer can follow a "
                "protein to the compartments the resource places it in.",
                limitations=(
                    Limitation(
                        "The resource ships one table per organism; the graph reads "
                        "the human table and leaves the mouse and rat tables."
                    ),
                    Limitation(
                        "A row states the resource's own integrated confidence and "
                        "not the weight of any one line of evidence behind it."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one protein and vocabulary term, with the term's name "
                    "and the resource's confidence score."
                ),
            ),
        ),
    )
