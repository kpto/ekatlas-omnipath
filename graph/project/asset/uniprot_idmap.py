"""The cross-reference asset: one accession system to another."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "uniprot_idmap_ftp"


class UniprotIdMap(Asset):

    options = AssetOptions(
        name="uniprot_idmap",
        version="unversioned",
        profile=AssetProfile(
            subject="cross-references between molecule identifier systems",
            coverage="human accessions with the other systems' identifiers each is known by",
            authority=AssetAuthority.PRIMARY,
            basis=(
                "an accession authority's own mapping file, one row per accession, "
                "identifier system and identifier"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                "all_varchar": "true",
            },
            members={"mappings": "url__HUMAN_9606_idmapping.dat.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the other systems' identifiers each accession is known by, so "
                "the graph can state that two of its molecules are one.",
                limitations=(
                    Limitation(
                        "The file states no column names and no header, so the "
                        "declaration fixes the columns by position."
                    ),
                    Limitation(
                        "The authority records the cross-references it curates; a "
                        "pair it does not state is not a pair the graph can resolve."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one accession, identifier system and identifier."),
            ),
        ),
    )
