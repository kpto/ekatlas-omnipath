"""The transcription-factor census asset of one curation."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "vaquerizales2009"


class VaquerizalesCensus(Asset):

    options = AssetOptions(
        name="vaquerizales2009",
        version="unversioned",
        profile=AssetProfile(
            subject="the genes a census classifies as encoding transcription factors",
            coverage=(
                "one row per locus, with the class the census assigns, its Ensembl gene, "
                "its DNA-binding family and its gene symbol"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a published census, one row per transcription-factor locus with its "
                "classification"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # A prose head and a table marker precede the header; the file quotes
                # nothing and its rows are ragged, so the dialect is stated.
                "skip": "11",
                "all_varchar": "true",
                "quote": "none",
                "escape": "none",
                "strict_mode": "false",
                "null_padding": "true",
            },
            members={
                "vaquerizales_rows": (
                    "supp_table_s3__41576_2009_BFnrg2538_MOESM6_ESM.txt"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the loci the census classifies, one row per locus, with the class "
                "and the gene symbol, so a consumer can read which genes the curation "
                "calls transcription factors.",
                limitations=(
                    Limitation(
                        "The census states a class and a DNA-binding family for each "
                        "locus; the graph reads the class and leaves the family."
                    ),
                    Limitation(
                        "A locus the census states no gene symbol for supplies no "
                        "annotation."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one locus the census classifies, with its class, Ensembl "
                    "gene, DNA-binding family and gene symbol."
                ),
            ),
        ),
    )
