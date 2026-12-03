"""The drug-target asset of one curated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "cancerdrugs_db"


class CancerDrugsDb(Asset):

    options = AssetOptions(
        name="cancerdrugs_db",
        version="unversioned",
        profile=AssetProfile(
            subject="the cancer drugs a curated resource lists and their targets",
            coverage=(
                "one row per drug, with its approval bodies, its identifiers, its "
                "indications and the genes it targets"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated cancer-drug list, one row per drug with a target gene list"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "all_varchar": "true"},
            members={"cancerdrugs_rows": "url__cancerdrugsdb.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the drugs the resource lists and the genes it targets, one row "
                "per drug, so a consumer can follow a drug to what it acts on.",
                limitations=(
                    Limitation(
                        "The row is the resource's curation of approvals and targets; "
                        "the graph reads the drug identifier and the target list and "
                        "leaves the approval flags and the indications."
                    ),
                    Limitation(
                        "The target list is one cell of semicolon-separated symbols; "
                        "the graph expands it in a relation."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one drug the resource lists, with the genes it targets."
                ),
            ),
        ),
    )
