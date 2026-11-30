"""The structure-to-protein mapping asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "pdb_chains"


class PdbChains(Asset):

    options = AssetOptions(
        name="pdb_chains",
        version="unversioned",
        profile=AssetProfile(
            subject="structures and the protein chains they resolve to",
            coverage="experimental structures, the chain each one holds and the protein accession it maps to",
            authority=AssetAuthority.REFERENCE,
            basis="a cross-reference table, one row per structure chain and protein range",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "skip": "1",
                "strict_mode": "false",
                "null_padding": "true",
            },
            members={"chains": "url__pdb_chain_uniprot.tsv.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read which protein a structure chain resolves to, so a consumer can follow a molecule to the structures it was observed in.",
                limitations=(
                    Limitation(
                        "The table states the chain's residue ranges but the graph reads the structure, the chain and the accession only, so a range is not carried."
                    ),
                    Limitation(
                        "A structure holding a molecule is not evidence that the molecule's interaction occurs; it is evidence that it was observed in that structure."
                    ),
                ),
            ),
            claims=(Claim("One row is one structure chain and the protein range it maps to."),),
        ),
    )
