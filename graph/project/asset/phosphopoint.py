"""The kinase-substrate pair asset of one phosphorylation resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "phosphopoint"


class PhosphoPoint(Asset):

    options = AssetOptions(
        name="phosphopoint",
        version="unversioned",
        profile=AssetProfile(
            subject="kinase-substrate pairs a phosphorylation resource relates",
            coverage=(
                "one row per kinase and substrate the resource relates, with the "
                "category it assigns the pair"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated relation between a kinase and the proteins it phosphorylates, "
                "one row per pair stated by gene symbol"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ";",
                # The header repeats a column name, so the columns are read by
                # position under a stated head of five fields.
                "header": "false",
                "skip": "1",
                "all_varchar": "true",
            },
            members={"phosphopoint_pairs": "url__phosphopoint.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the kinase-substrate pairs the resource relates, one row per pair, "
                "so a consumer can follow which kinases act on a protein.",
                limitations=(
                    Limitation(
                        "A row states no residue and no position, so the pair carries no "
                        "site; the category the resource assigns is read but not carried."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one kinase and one substrate the resource relates by gene "
                    "symbol."
                ),
            ),
        ),
    )
