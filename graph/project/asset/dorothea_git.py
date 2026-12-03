"""The fuller-regulon asset of one transcription-factor resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "dorothea_git"


class DorotheaGit(Asset):

    options = AssetOptions(
        name="dorothea_git",
        version="unversioned",
        profile=AssetProfile(
            subject="the transcription-factor regulons a resource states in full",
            coverage=(
                "one row per transcription factor and target gene, with the mode of "
                "regulation, the confidence and the evidence behind it"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a regulon resource shipped as one serialised R object holding its "
                "entire database, one row per factor and target"
            ),
        ),
        layout=AssetLayout(
            kind="rdata",
            locator=str(SOURCES),
            format="rdata",
            properties={"all_varchar": "true"},
            members={
                "dorothea_git_rows": "rda_entire_database__entire_database.rda"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the transcription-factor to target regulations the resource "
                "states in full, one row per factor and target, so a consumer can "
                "follow what a factor regulates.",
                limitations=(
                    Limitation(
                        "The resource states its mode as a signed number and its "
                        "confidence as a letter; the graph carries both as stated."
                    ),
                    Limitation(
                        "The graph reads the factor, target, mode and confidence and "
                        "leaves the per-evidence-type flags and the reference."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one transcription factor, target gene and mode the "
                    "resource states."
                ),
            ),
        ),
    )
