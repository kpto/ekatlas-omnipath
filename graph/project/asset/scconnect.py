"""The curated signalling pair asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "scconnect"


class Scconnect(Asset):

    options = AssetOptions(
        name="scconnect",
        version="unversioned",
        profile=AssetProfile(
            subject="curated signalling pairs between a ligand and its target",
            coverage="ligand and target gene pairs a curated single-cell resource states, where both sides are genes",
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource, one row per ligand and target",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                # The resource also states drugs and metabolites; the graph reads
                # the rows where both sides are human genes.
                "where": (
                    "ligand_gene_symbol <> '' AND target_gene_symbol <> '' AND "
                    "target_species LIKE '%Human%' AND ligand_species LIKE '%Human%'"
                ),
            },
            members={"signalling_pairs": "intera__interactions.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the gene-gene pairs a curated resource states as a ligand acting "
                "on a target, one row per pair.",
                limitations=(
                    Limitation(
                        "A row states a ligand and a target gene; the graph reads the pair "
                        "and not the effect, the tissue or the reference."
                    ),
                ),
            ),
            claims=(Claim("One row is one ligand and target gene the resource states."),),
        ),
    )
