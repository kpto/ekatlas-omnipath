"""The merged regulome asset of one combined resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "collectri2"


class CollecTri2(Asset):

    options = AssetOptions(
        name="collectri2",
        version="unversioned",
        profile=AssetProfile(
            subject="the merged transcription-factor to target regulome",
            coverage=(
                "one row per transcription factor and target gene, with the sign of "
                "regulation and the factor's category"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a combined resource that merges several curated and predicted "
                "transcription-factor target sets, one row per pair"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file opens with one provenance line before its header row.
                "skip": "1",
                "all_varchar": "true",
            },
            members={"collectri2_rows": "combined__CollecTRI2-combined.tsv.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the merged regulome a combined resource states, one row per "
                "factor and target, so the regulation layer can count a source that "
                "states a sign.",
                limitations=(
                    Limitation(
                        "A row is the combined resource's own reading of the sets it "
                        "merged; it is not one independent observation."
                    ),
                    Limitation(
                        "The resource states the pair's sign as a signed number and the "
                        "factor's category; the graph reads the sign as the word it "
                        "denotes and leaves the category on the relation."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one factor, target and sign the combined resource "
                    "states."
                ),
            ),
        ),
    )
