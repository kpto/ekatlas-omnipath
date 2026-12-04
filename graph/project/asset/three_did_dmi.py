"""The domain-motif interactions a resource extracts from structures."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "3did_dmi"


class ThreeDidDmi(Asset):

    options = AssetOptions(
        name="three_did_dmi",
        version="unversioned",
        profile=AssetProfile(
            subject="domain-motif interactions observed in structures",
            coverage=(
                "every domain-motif pair the resource states, with each structure it "
                "was observed in, the two chains and their residue ranges and the score"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a resource shipped as one flat file in blocks: one block per "
                "domain-motif pair, one line per structure instance"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="three_did",
            properties={"id": "dmi"},
            members={"dmi_structures": "url__3did_dmi_flat.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the domain-motif interactions a resource extracts from "
                "structures, one row per structure instance, so a consumer can follow "
                "which structures show a domain family and a motif in contact and "
                "where.",
                limitations=(
                    Limitation(
                        "The resource names the domain family by its Pfam short name "
                        "and the motif by its own identifier, and the chains by the "
                        "author's identifiers; a relation resolves each chain to the "
                        "protein it maps to."
                    ),
                    Limitation(
                        "The resource also states the motif's pattern and the "
                        "interacting residue pairs; the graph reads the instance and "
                        "not the pattern or the contacts."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one structure, the two chains it holds and the "
                    "domain-motif pair the structure shows them mediating."
                ),
            ),
        ),
    )
