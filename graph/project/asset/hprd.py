"""The curated protein interaction asset, shipped as a tar archive."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "hprd_all"


class Hprd(Asset):

    options = AssetOptions(
        name="hprd",
        version="unversioned",
        profile=AssetProfile(
            subject="curated protein-protein interactions",
            coverage="human protein pairs a curated resource states, with the experiment and the references",
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource distributed as flat files in one archive, one row per pair",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                "tar_member": "BINARY_PROTEIN_PROTEIN_INTERACTIONS.txt",
                # The resource writes a symbol it does not consider an official name
                # wrapped in dollar signs, and a placeholder dash where it names no
                # protein; the graph cannot claim the gene-symbol system for either,
                # so it does not read those rows.
                "where": (
                    "symbol_a NOT LIKE '%$%' AND symbol_b NOT LIKE '%$%' "
                    "AND symbol_a <> '-' AND symbol_b <> '-'"
                ),
            },
            members={"protein_interactions": "url_rescued__HPRD_FLAT_FILES_041310.tar.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein-protein interactions a curated resource states, so the interaction layer can count a source that names its molecules by gene symbol.",
                limitations=(
                    Limitation(
                        "A row states the pair, the experiment and the references; the graph reads the pair and the references, not the experiment or the residue details."
                    ),
                    Limitation(
                        "The resource is a static release; a pair it does not state is not evidence of absence."
                    ),
                    Limitation(
                        "The resource wraps a symbol it does not consider an official name in dollar signs, such as '$ZBTB8$', and writes a dash where it names no protein; the graph does not read either, because it cannot claim the gene-symbol system for a name the resource itself marks as unrecognised or absent."
                    ),
                ),
            ),
            claims=(Claim("One row is one protein pair the resource states."),),
        ),
    )
