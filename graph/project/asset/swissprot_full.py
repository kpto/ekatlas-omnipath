"""The cross-references a UniProt knowledgebase entry states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "swissprot_full"


class SwissprotFull(Asset):

    options = AssetOptions(
        name="swissprot_full",
        version="unversioned",
        profile=AssetProfile(
            subject="the cross-references a curated protein knowledgebase states",
            coverage=(
                "one row per entry and cross-reference the knowledgebase states in "
                "the gene, reference-sequence and entry-name systems"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a curated protein knowledgebase shipped as one flat file of entries, "
                "one block per entry with code-labelled lines"
            ),
        ),
        layout=AssetLayout(
            kind="flatfile",
            locator=str(SOURCES),
            format="uniprot_flatfile",
            properties={
                "systems": "GeneID,RefSeq",
                "name_system": "ID",
            },
            members={
                "swissprot_cross_references": "url__uniprot_sprot.dat.gz"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the entry's cross-references, one row per entry and reference, "
                "so a consumer can resolve an accession onto the identifier the "
                "entry states in the gene and reference-sequence systems.",
                limitations=(
                    Limitation(
                        "The knowledgebase states many more lines per entry; the "
                        "graph reads the accession, the entry's own name and the "
                        "two cross-reference systems and leaves the sequence, the "
                        "features and the other cross-references."
                    ),
                    Limitation(
                        "The knowledgebase states every organism; the graph reads "
                        "whatever accessions it states, not only the human ones."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one entry and one cross-reference, with the entry's "
                    "accession, the system and the identifier it states."
                ),
            ),
        ),
    )
