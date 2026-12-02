"""The curated metabolite reference list asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "refmet"


class Refmet(Asset):

    options = AssetOptions(
        name="refmet",
        version="unversioned",
        profile=AssetProfile(
            subject="a reference list of metabolites with the identifiers each carries",
            coverage=(
                "one row per reference metabolite with the identifiers of the "
                "chemical systems the list states for it"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a curated reference list, one row per metabolite with its name, its "
                "class and the identifiers of several systems"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={"delimiter": ",", "all_varchar": "true"},
            members={"refmet_metabolites": "refmet.csv__refmet_download.php"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the identifiers the list states for each metabolite, so a "
                "consumer holding one system's identifier can reach another's.",
                limitations=(
                    Limitation(
                        "A row states a value for a system only where the list records "
                        "one, so most rows carry two or three."
                    ),
                    Limitation(
                        "The list also states each metabolite's class and formula; the "
                        "graph reads the identifiers and not the classes."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one reference metabolite and the identifiers the list "
                    "states for it."
                ),
            ),
        ),
    )
