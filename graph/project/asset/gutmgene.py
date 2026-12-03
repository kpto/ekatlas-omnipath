"""The gut-microbiota to host-gene effects a curated resource records."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "gutmgene"


class Gutmgene(Asset):

    options = AssetOptions(
        name="gutmgene",
        version="unversioned",
        profile=AssetProfile(
            subject="the effects a curated resource records of gut microbiota on host genes",
            coverage=(
                "one row per recorded effect, naming the microbe, the host gene, the "
                "direction of the effect and the study behind it"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource of gut-microbiota to host-gene associations, one "
                "row per effect with the microbe, the gene, the alteration and the "
                "publication"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                "all_varchar": "true",
                # A handful of rows carry a byte sequence the reader rejects as
                # malformed text; the read keeps every row and leaves that byte out.
                "ignore_errors": "true",
                "strict_mode": "false",
            },
            members={
                "gutmgene_rows": "url_rescued__gut-microbe-host-gene.csv"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the effects the resource records, one row per microbe and host "
                "gene, so a consumer can follow which gut microbes a resource records "
                "as acting on a gene.",
                limitations=(
                    Limitation(
                        "The file states the host gene's symbol and its Entrez "
                        "identifier; the graph reads the identifier, which separates a "
                        "human gene from a mouse gene of the same name."
                    ),
                    Limitation(
                        "The direction the file states (activation or inhibition) is "
                        "its own word and is carried as stated."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one effect the resource records, with the microbe, the "
                    "host gene, the alteration and the study it cites."
                ),
            ),
        ),
    )
