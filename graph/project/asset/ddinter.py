"""The drug interaction asset: one table per severity category."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "ddinter"


class Ddinter(Asset):

    options = AssetOptions(
        name="ddinter",
        version="unversioned",
        profile=AssetProfile(
            subject="interactions between drugs",
            coverage=(
                "marketed drugs and the other drugs a curated resource records as "
                "interacting with them, with the severity it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated interaction resource distributed as one table per category, "
                "one row per drug pair"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ",", "skip": "0"},
            members={"drug_interactions": "*ddinter_downloads_code_*.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the drug pairs a curated resource records as interacting, with the "
                "severity it states, so a consumer can read what is recorded about "
                "giving two drugs together.",
                limitations=(
                    Limitation(
                        "A row states a pair and a severity; it states no mechanism, no "
                        "effect and no reference."
                    ),
                    Limitation(
                        "The resource distributes its rows across files by category; the "
                        "graph reads every file with the same columns and does not carry "
                        "the file's category."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one drug pair and the severity the resource states for it."
                ),
            ),
        ),
    )
