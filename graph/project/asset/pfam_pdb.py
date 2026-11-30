"""The protein domain mapping asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "pfam_pdb"


class PfamPdb(Asset):

    options = AssetOptions(
        name="pfam_pdb",
        version="unversioned",
        profile=AssetProfile(
            subject="protein domains and the structures that contain them",
            coverage=(
                "protein accessions, the domain the family vocabulary assigns to a "
                "region of each, and the structure chains that region appears in"
            ),
            authority=AssetAuthority.REFERENCE,
            basis="a mapping table, one row per structure chain and domain region",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "skip": "1",
                # The table's rows are ragged and its numeric columns are read as
                # text so identifiers stay as the table writes them.
                "strict_mode": "false",
                "null_padding": "true",
                "all_varchar": "true",
            },
            members={"domain_rows": "url__pdb_pfam_mapping.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read which domain a protein region belongs to, one row per structure "
                "chain and domain region, so a consumer can read a protein's parts and "
                "the structures they appear in.",
                limitations=(
                    Limitation(
                        "A row is a mapping between a structure chain, a protein region "
                        "and a domain; the graph reads the protein, the domain and the "
                        "region, not the structure's coordinates."
                    ),
                ),
            ),
            claims=(Claim("One row is one structure chain and the domain region it contains."),),
        ),
    )
