"""The curated ligand-receptor pair asset in an R workspace of several tables."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "cellchatdb"


class CellChatDb(Asset):

    options = AssetOptions(
        name="cellchatdb",
        version="unversioned",
        profile=AssetProfile(
            subject="curated ligand-receptor pairs",
            coverage=(
                "the human pairs of the resource whose two sides are single gene "
                "symbols, with the interaction and pathway the resource names"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource shipped as one serialised R object holding four "
                "tables; the interaction table is the first of them"
            ),
        ),
        layout=AssetLayout(
            kind="rdata",
            locator=str(SOURCES),
            format="rdata",
            properties={
                # The object holds four tables and does not name them, so the
                # interaction table is stated by its position (F-37).
                "position": "0",
                "where": (
                    "regexp_matches(ligand, '^[A-Za-z0-9.-]+$') AND "
                    "regexp_matches(receptor, '^[A-Za-z0-9.-]+$')"
                ),
            },
            members={"cellchat_pairs": "human__CellChatDB.human.rda"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the ligand-receptor pairs a curated resource states, one row per "
                "pair, so the ligand-receptor layer can count it.",
                limitations=(
                    Limitation(
                        "The resource states a complex as its members joined by an "
                        "underscore, such as 'ITGA3_ITGB1'; the graph reads the rows "
                        "whose two sides are single symbols and not the complex rows."
                    ),
                    Limitation(
                        "The object holds four tables and states no names for them, so "
                        "the graph reads the interaction table by its position; a "
                        "reordered file would move it (F-37)."
                    ),
                    Limitation(
                        "The resource states an agonist, an antagonist and a co-"
                        "receptor with each pair; the graph reads the pair only."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one ligand and the receptor the resource pairs it with."
                ),
            ),
        ),
    )
