"""The drug target mapping asset, read from the resource's database."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "chembl"


class ChemblTargets(Asset):

    options = AssetOptions(
        name="chembl_targets",
        version="unversioned",
        profile=AssetProfile(
            subject="drug targets and the protein accessions they correspond to",
            coverage="the resource's target identifiers for human single proteins and the accession each names",
            authority=AssetAuthority.REFERENCE,
            basis="the resource's database, one row per target and accession",
        ),
        layout=AssetLayout(
            kind="sqlite",
            locator=str(SOURCES),
            format="sqlite_query",
            properties={
                "member": "chembl_36/chembl_36_sqlite/chembl_36.db",
                # The mapping only: the resource's activity table is far larger and
                # is not read.
                "query": (
                    "SELECT DISTINCT td.chembl_id AS target, cs.accession AS accession "
                    "FROM target_dictionary td "
                    "JOIN target_components tc ON tc.tid = td.tid "
                    "JOIN component_sequences cs ON cs.component_id = tc.component_id "
                    "WHERE td.organism = 'Homo sapiens' "
                    "AND cs.accession IS NOT NULL AND cs.accession <> ''"
                ),
            },
            members={"chembl_targets": "download__chembl_36_sqlite.tar.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read which protein accession the resource's target identifier names, so "
                "a consumer holding either can reach the other.",
                limitations=(
                    Limitation(
                        "The database also states assays and activity measurements; the "
                        "graph reads the target mapping and not the activities, because "
                        "the activity table is 24 million rows and its joins do not "
                        "complete in build time."
                    ),
                    Limitation(
                        "The query selects human single-protein targets, so a complex or "
                        "non-human target is not read."
                    ),
                ),
            ),
            claims=(Claim("One row is one target identifier and the accession it names."),),
        ),
    )
