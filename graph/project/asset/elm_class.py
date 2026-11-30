"""The motif class vocabulary asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "elm_class"


class ElmClass(Asset):

    options = AssetOptions(
        name="elm_class",
        version="unversioned",
        profile=AssetProfile(
            subject="the vocabulary of short linear motif classes",
            coverage="the motif classes the resource defines, with each class's identifier and name",
            authority=AssetAuthority.REFERENCE,
            basis="the resource's index, one row per class",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "skip": "5",
                "strict_mode": "false",
                "null_padding": "true",
            },
            members={"elm_classes": "url__elms_index.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the motif classes the resource defines, one row per class, so a "
                "consumer can read what a motif identifier means.",
                limitations=(Limitation("A class's description, pattern and counts are not read."),),
            ),
            claims=(Claim("One row is one motif class."),),
        ),
    )
