"""The curated interaction asset of one cell-map resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "macrophage"


class Macrophage(Asset):

    options = AssetOptions(
        name="macrophage",
        version="unversioned",
        profile=AssetProfile(
            subject="the interactions a curated cell-signalling map records",
            coverage=(
                "one row per interaction of a protein-binding kind, with the two "
                "partners, the location, the method and the reference"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated signalling map in a legacy workbook, one row per "
                "interaction with a type"
            ),
        ),
        layout=AssetLayout(
            kind="xls",
            locator=str(SOURCES),
            format="xls",
            properties={
                # The sheet opens with a legend and a two-row header whose names
                # repeat, so the columns are fixed by a declared header.
                "skip": "5",
                "header_names": (
                    "interaction_no,gene_a,gene_a_id,gene_a_type,gene_a_map,"
                    "gene_b,gene_b_id,gene_b_type,gene_b_map,interaction_type,"
                    "interaction_location,pubmed_id,species,cell_type,method,notes,"
                    "description,aliases,other,pathway,sub_pathway,contributor"
                ),
                # Only the binding rows are physical interactions.
                "where": "interaction_type = 'Binding'",
            },
            members={"macrophage_rows": "url__12918_2010_452_MOESM2_ESM.XLS"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the interactions the map records as binding, one row per pair, "
                "so a consumer can follow what binds what.",
                limitations=(
                    Limitation(
                        "The map also records non-binding relations "
                        "(phosphorylation, activation and others); the graph reads the "
                        "binding rows and leaves the rest."
                    ),
                    Limitation(
                        "A partner cell may state a complex or a family rather than a "
                        "gene; a row whose partners are not both gene symbols is not "
                        "read."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one binding pair, with the map's location and reference."
                ),
            ),
        ),
    )
