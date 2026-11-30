"""The curated modification site asset with its enzymes."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "dbptm"


class Dbptm(Asset):

    options = AssetOptions(
        name="dbptm",
        version="unversioned",
        profile=AssetProfile(
            subject="post-translational modification sites and their enzymes",
            coverage="substrate residues a curated resource states, with the enzyme where it states one",
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource, one row per substrate, residue and modification",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The resource states many sites without an enzyme; the graph reads
                # the rows where an enzyme is stated.
                "where": "kinase <> ''",
            },
            members={"enzyme_substrates": "old_table__old_dbptm.tab"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the enzyme-substrate modifications a curated resource states, one "
                "row per enzyme, substrate, residue and modification.",
                limitations=(
                    Limitation(
                        "The resource states a modification type and a residue; the graph "
                        "reads the pair, the residue and the source, not the type or the "
                        "references."
                    ),
                    Limitation(
                        "The enzyme is stated as a gene symbol and the substrate as an "
                        "accession, so the edge joins two systems as the row states them."
                    ),
                ),
            ),
            claims=(Claim("One row is one enzyme and the substrate residue it modifies."),),
        ),
    )
