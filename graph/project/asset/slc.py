"""The solute-carrier substrate asset of one curated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "slc"


class Slc(Asset):

    options = AssetOptions(
        name="slc",
        version="unversioned",
        profile=AssetProfile(
            subject="the substrates a curated set of human solute carriers transports",
            coverage=(
                "one row per carrier and substrate term it is stated to transport, with "
                "the carrier's gene identifiers and the term's subontology"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated workbook whose substrate sheet maps each carrier to the "
                "ontology terms it transports"
            ),
        ),
        layout=AssetLayout(
            kind="xlsx",
            locator=str(SOURCES),
            format="xlsx",
            properties={"sheet": "xl/worksheets/sheet3.xml"},
            members={"slc_substrate_rows": "table_s1__meixner2020-S1.xlsx"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the substrates the resource states for each carrier, one row per "
                "carrier and ontology term, so a consumer can read what a solute carrier "
                "is stated to transport.",
                limitations=(
                    Limitation(
                        "The workbook holds three sheets; the graph reads the substrate "
                        "sheet and not the annotation sheet or the introduction."
                    ),
                    Limitation(
                        "A substrate is a term in a chemical vocabulary, not a measured "
                        "flux; the graph reads the term and the subontology it belongs to."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one carrier and one substrate term the resource states."
                ),
            ),
        ),
    )
