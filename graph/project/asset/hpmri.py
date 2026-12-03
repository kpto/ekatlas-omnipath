"""The receptor family a plasma-membrane receptome resource states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "hpmri"


class Hpmri(Asset):

    options = AssetOptions(
        name="hpmri",
        version="unversioned",
        profile=AssetProfile(
            subject="the receptor family a plasma-membrane receptome states",
            coverage=(
                "one row per receptor gene, with its name and the family the "
                "resource places it in"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a receptor resource shipped as one page per gene inside an archive, "
                "each page naming the gene, its symbol and its family"
            ),
        ),
        layout=AssetLayout(
            kind="archive",
            locator=str(SOURCES),
            format="archive_fields",
            properties={
                "suffix": ".html",
                "fields": (
                    "entrez=GId=(\\d+),"
                    "symbol=<title>HPMR - rec ([A-Za-z0-9_.-]+),"
                    "family=FamId=[0-9.]+&ProtType=rec[^>]*>([^<|]+)"
                ),
            },
            members={
                "hpmri_receptors": "genes_rescued__genes.tar.gz"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the receptors the resource states, one row per gene with its "
                "symbol and family, so a consumer can follow a receptor to the family "
                "a resource places it in.",
                limitations=(
                    Limitation(
                        "The resource states a page of free text per gene; the graph "
                        "reads the gene identifier, the symbol and the family and "
                        "leaves the rest of the page."
                    ),
                    Limitation(
                        "The family is the resource's own class and is carried as the "
                        "annotation's value, not resolved onto a vocabulary."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one receptor gene, with its identifier, its symbol and "
                    "the family the resource places it in."
                ),
            ),
        ),
    )
