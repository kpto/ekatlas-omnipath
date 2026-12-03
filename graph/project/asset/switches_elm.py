"""The regulatory switches a motif resource states between two proteins."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "switches.elm"


class SwitchesElm(Asset):

    options = AssetOptions(
        name="switches_elm",
        version="1",
        profile=AssetProfile(
            subject="the regulatory switches a motif resource states",
            coverage=(
                "one row per regulatory switch, with the two proteins, the switch's "
                "type and mechanism, the affected side, the modification and the "
                "references"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated motif resource shipped as a delimited switch table, one "
                "row per switch with carriage-return line endings"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # A switch names a protein on each side in the resource's own
                # prefixed system; the graph reads the switches between two
                # proteins and leaves those onto a domain or a small molecule.
                "where": "id_a LIKE 'UNIPROT:%' AND id_b LIKE 'UNIPROT:%'",
            },
            members={"switches_elm_rows": "url__switches.ELM-v1.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the regulatory switches the resource states, one row per "
                "switch with the two proteins, the type and mechanism and the "
                "references, so a consumer can follow which protein pair a switch "
                "relates and how it is regulated.",
                limitations=(
                    Limitation(
                        "The resource states a switch between two proteins, a protein "
                        "and a domain, or a protein and a small molecule; the graph "
                        "reads the switches between two proteins and leaves the rest."
                    ),
                    Limitation(
                        "The file separates its records with carriage returns and no "
                        "newline, which the reader handles."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one regulatory switch, with the two participants, "
                    "its type and mechanism, the affected side and the references."
                ),
            ),
        ),
    )
