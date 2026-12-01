"""The curated adhesion interaction asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "adhesome"


class Adhesome(Asset):

    options = AssetOptions(
        name="adhesome",
        version="unversioned",
        profile=AssetProfile(
            subject="curated interactions between adhesion proteins",
            coverage=(
                "the resource's rows whose mechanism word is binding, activation or "
                "inhibition, one row per pair, mechanism, effect and publication"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource's interaction table, one row per pair, mechanism, "
                "effect word, publication and attributed database"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                "where": "lower(\"type\") IN ('binding', 'activation', 'inhibition')",
            },
            members={"adhesome_interactions": "interactions__interactions.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the binding, activation and inhibition rows the resource states "
                "between adhesion proteins, with the effect code and the publication "
                "it records.",
                limitations=(
                    Limitation(
                        "The file states other mechanism words - phosphorylation, "
                        "dephosphorylation, GEF, colocalization and others - which the "
                        "graph does not read here."
                    ),
                    Limitation(
                        "The file merges rows attributed to three databases; the graph "
                        "reads them as one asserting source and keeps the attributed "
                        "database on each row."
                    ),
                    Limitation(
                        "The resource also states a component table with functional "
                        "categories, which the graph does not read yet."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one pair, mechanism word, effect code, publication and "
                    "attributed database the resource records."
                ),
            ),
        ),
    )
