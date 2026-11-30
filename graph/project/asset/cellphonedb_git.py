"""The curated ligand-receptor pair asset, protein pairs only."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "cellphonedb_git"


class CellphonedbGit(Asset):

    options = AssetOptions(
        name="cellphonedb_git",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs between proteins",
            coverage="protein ligand and receptor pairs a curated resource states, where both sides are accessions",
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource, one row per ligand and receptor",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                # The resource states parts of complexes and small molecules as
                # partners too; the graph reads the rows where both sides are
                # protein accessions.
                "where": (
                    "regexp_matches(partner_a, '^[A-Z][0-9][A-Z0-9]{4,8}$') AND "
                    "regexp_matches(partner_b, '^[A-Z][0-9][A-Z0-9]{4,8}$')"
                ),
            },
            members={"cellphonedb_git_pairs": "interactions__interaction_input.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein ligand-receptor pairs a curated resource states, one "
                "row per pair, so the ligand-receptor layer can count a resource that "
                "names its proteins by accession.",
                limitations=(
                    Limitation(
                        "The resource also pairs proteins with complex names and small "
                        "molecules; the graph reads the protein-protein rows."
                    ),
                    Limitation(
                        "A row states a pair, a source and a classification; the graph "
                        "reads the pair only."
                    ),
                ),
            ),
            claims=(Claim("One row is one ligand and receptor the resource states."),),
        ),
    )
