"""The domain-domain interactions a resource extracts from structures."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "3did_ddi"


class ThreeDidDdi(Asset):

    options = AssetOptions(
        name="three_did_ddi",
        version="unversioned",
        profile=AssetProfile(
            subject="domain-domain interactions observed in structures",
            coverage=(
                "every domain pair the resource states, with each structure it was "
                "observed in, the two chains and their residue ranges, the score and "
                "the interacting residue pairs"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a resource shipped as one flat file in blocks: one block per domain "
                "pair, one line per structure instance"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="three_did",
            members={"ddi_structures": "url__3did_flat.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the domain-domain interactions a resource extracts from "
                "structures, one row per structure instance, so a consumer can follow "
                "which structures show two domain families in contact and where.",
                limitations=(
                    Limitation(
                        "The resource states the domain families as Pfam names and "
                        "accessions and the chains by the author's identifiers; a "
                        "relation resolves each chain to the protein it maps to."
                    ),
                    Limitation(
                        "The resource also states the interacting residue pairs; the "
                        "graph reads the instance and not the residue contacts."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one structure, the two chains it holds and the domain "
                    "pair the structure shows them mediating."
                ),
            ),
        ),
    )
