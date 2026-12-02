"""The membrane-topology prediction asset of one predictor."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "phobius"


class Phobius(Asset):

    options = AssetOptions(
        name="phobius",
        version="unversioned",
        profile=AssetProfile(
            subject="the membrane topology a predictor states for each human protein",
            coverage=(
                "one row per protein, with the number of transmembrane segments, "
                "whether a signal peptide is predicted and the topology string"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a predictor's output for the human proteome, one row per protein with "
                "its accession and its predicted topology"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "all_varchar": "true"},
            members={"phobius_rows": "url__phobius_human_proteome.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the topology the predictor states for each protein, so a consumer "
                "can read how many transmembrane segments a protein is predicted to "
                "carry.",
                limitations=(
                    Limitation(
                        "The row is a prediction, not a measurement; the graph reads it "
                        "as the predictor's own statement."
                    ),
                    Limitation(
                        "The predictor also states a signal peptide and a topology "
                        "string; the graph reads the topology as the segment count and "
                        "leaves the string."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one protein and the topology the predictor states for it."
                ),
            ),
        ),
    )
