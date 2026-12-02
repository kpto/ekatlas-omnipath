"""The enzyme nomenclature asset of one reference database."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "expasy"


class Expasy(Asset):

    options = AssetOptions(
        name="expasy",
        version="unversioned",
        profile=AssetProfile(
            subject="the nomenclature of enzyme commission numbers",
            coverage=(
                "one record per enzyme commission number, with its name, its "
                "alternate names, its catalytic activity and its cross-references"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "the nomenclature database's flat file, one record per commission "
                "number with code-labelled lines"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="line_code",
            properties={"record_end": "//", "code_width": "2"},
            members={"expasy_enzymes": "enzymes__enzyme.dat"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the enzyme commission numbers the database defines, one record per "
                "number, so a consumer can read what a number means and which proteins "
                "carry it.",
                limitations=(
                    Limitation(
                        "The file states the catalytic activity and the cross-references "
                        "as repeating lines; the graph joins a repeating code and reads "
                        "the identifier, the name and the alternate names."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One record is one enzyme commission number and the fields the "
                    "database states for it."
                ),
            ),
        ),
    )
