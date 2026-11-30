"""The curated phosphatase-substrate asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "depod"


class Depod(Asset):

    options = AssetOptions(
        name="depod",
        version="unversioned",
        profile=AssetProfile(
            subject="phosphatase-substrate relationships",
            coverage="human phosphatases and the protein substrates they dephosphorylate, with the site and reference",
            authority=AssetAuthority.PRIMARY,
            basis="a curated resource, one row per phosphatase and substrate",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The table states protein and non-protein substrates; the graph
                # reads the protein substrates, which have gene symbols.
                "where": (
                    "substrate_type = 'protein substrate' AND "
                    "substrate_source_organism LIKE 'Homo sapiens%'"
                ),
            },
            members={"phosphatase_substrates": "urls.0__DEPOD_201408_human_phosphatase-substrate.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the protein substrates a curated resource states for each "
                "phosphatase, one row per enzyme and substrate.",
                limitations=(
                    Limitation(
                        "A row states an enzyme, a substrate, a site and references; the "
                        "graph reads the pair and the site, not the assay or the references."
                    ),
                    Limitation(
                        "A dephosphorylation is a modification a source asserts, not an "
                        "observation in any cell."
                    ),
                ),
            ),
            claims=(Claim("One row is one phosphatase and substrate the resource states."),),
        ),
    )
