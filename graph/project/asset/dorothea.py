"""The transcription-factor regulon asset of one resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "dorothea"


class Dorothea(Asset):

    options = AssetOptions(
        name="dorothea",
        version="unversioned",
        profile=AssetProfile(
            subject="the transcription-factor regulons a resource states",
            coverage=(
                "one row per transcription factor and target gene, with the mode of "
                "regulation and the confidence the resource states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a regulon resource shipped as one serialised R object, one row per "
                "factor and target with a mode and a confidence"
            ),
        ),
        layout=AssetLayout(
            kind="rdata",
            locator=str(SOURCES),
            format="rdata",
            properties={"all_varchar": "true"},
            members={"dorothea_rows": "dorothea_hs__dorothea_hs.rda"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the transcription-factor to target regulations the resource "
                "states, one row per factor and target, so a consumer can follow what "
                "a factor regulates.",
                limitations=(
                    Limitation(
                        "A row is the resource's own inference or curation, with its own "
                        "confidence; the graph reads the pair, the mode and the "
                        "confidence it states."
                    ),
                    Limitation(
                        "The resource states its mode as a signed number and its "
                        "confidence as a letter; the graph carries both as stated."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one transcription factor, target gene, mode of "
                    "regulation and confidence the resource states."
                ),
            ),
        ),
    )
