"""The domain regions a protein family resource states, read for named proteins."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "pfam_up"


class PfamUp(Asset):

    options = AssetOptions(
        name="pfam_up",
        version="unversioned",
        profile=AssetProfile(
            subject="the domain regions a protein family resource states",
            coverage=(
                "a sequence accession, the family it matches and the region the family "
                "matches in, for the resource's whole sequence model"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the resource's regions table, one row per matched sequence and family "
                "region"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": "\t", "all_varchar": "true"},
            members={"pfam_regions": "url__Pfam-A.regions.tsv.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the domain regions a protein family resource states for the "
                "proteins the graph names, so a consumer can read a named protein's "
                "parts.",
                limitations=(
                    Limitation(
                        "The table states more than two hundred million regions over the "
                        "resource's whole sequence model, most of them sequences the "
                        "graph does not name; a relation keeps the regions whose sequence "
                        "accession is a protein the graph names."
                    ),
                    Limitation(
                        "The table states the family accession and no family name, so the "
                        "annotation carries the accession as its term."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one sequence accession, one family and the region the "
                    "family matches in it."
                ),
            ),
        ),
    )
