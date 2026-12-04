"""The PDB entries a protein accession maps to, from the authority's own listing."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "uniprot_pdb"


class UniprotPdb(Asset):

    options = AssetOptions(
        name="uniprot_pdb",
        version="unversioned",
        profile=AssetProfile(
            subject="the PDB entries a protein accession maps to",
            coverage=(
                "one row per PDB entry and the protein accession the authority "
                "states for it"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a protein authority's own cross-reference listing, one PDB entry "
                "per line with the accessions it maps to"
            ),
        ),
        layout=AssetLayout(
            kind="listing",
            locator=str(SOURCES),
            format="pdb_uniprot",
            members={"uniprot_pdb_pairs": "url__pdbtosp.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the PDB entries the authority maps its accessions to, one row "
                "per entry and accession, so a consumer can follow a protein to the "
                "structures the authority records for it.",
                limitations=(
                    Limitation(
                        "The listing states the PDB entry and the accessions it maps "
                        "to and not a chain; the graph reads the entry as a structure "
                        "record without a chain."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one PDB entry and one accession it maps to."),
            ),
        ),
    )
