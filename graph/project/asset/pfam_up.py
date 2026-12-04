"""A protein family resource's domain regions, at a scale the graph leaves."""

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
                "a protein sequence accession, the family it matches and the region it "
                "matches in, for the resource's whole sequence model"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "the resource's regions table, one row per matched sequence and family "
                "region"
            ),
        ),
        layout=AssetLayout(kind="csv", locator=str(SOURCES)),
        meaning=Meaning(
            purpose=Purpose(
                "Inspect the domain regions a protein family resource states, so the "
                "graph records what it states: a sequence accession, a family and the "
                "region the family matches.",
                limitations=(
                    Limitation(
                        "The table states more than two hundred million regions over the "
                        "resource's whole sequence model, most of them sequences that are "
                        "not the proteins the graph names; the graph inspects it and "
                        "declares no relation rather than read a table of that scale."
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
