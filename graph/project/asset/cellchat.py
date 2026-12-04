"""The non-human ligand-receptor pairs of a cell-cell communication resource."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "cellchat"


class Cellchat(Asset):

    options = AssetOptions(
        name="cellchat",
        version="unversioned",
        profile=AssetProfile(
            subject="the non-human ligand-receptor pairs of a communication resource",
            coverage=(
                "the zebrafish and mouse pairs of the resource, with a complex side "
                "written as its members joined by an underscore"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a communication resource shipped as serialised R objects, one per "
                "organism; the resource's human object is read from its sibling asset"
            ),
        ),
        layout=AssetLayout(
            kind="rdata",
            locator=str(SOURCES),
            format="rdata",
            properties={"position": "0"},
            members={
                "cellchat_zebrafish_pairs": "download__CellChatDB.zebrafish.rda",
                "cellchat_mouse_pairs": "download__CellChatDB.mouse.rda",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the zebrafish and mouse ligand-receptor pairs a communication "
                "resource states, one row per pair, so the ligand-receptor layer can "
                "count them beside the resource's human pairs.",
                limitations=(
                    Limitation(
                        "The resource writes a complex as its members joined by an "
                        "underscore and its non-human symbols in lower case; the graph "
                        "raises a symbol to the upper case it keys molecules by."
                    ),
                    Limitation(
                        "The resource's human object is a byte-identical file read "
                        "through the resource's sibling asset, so this asset reads the "
                        "non-human objects only."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one ligand and the receptor the resource pairs it with."),
            ),
        ),
    )
