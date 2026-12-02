"""The curated kinase-substrate asset in the site-level export."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "kea"


class Kea(Asset):

    options = AssetOptions(
        name="kea",
        version="unversioned",
        profile=AssetProfile(
            subject="kinase to substrate modifications at phosphorylation sites",
            coverage=(
                "the resource's kinase-substrate rows whose substrate field names a "
                "symbol and a residue, one row per pair, residue, publication and "
                "attributed database"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a resource that collects phosphorylation sites from several "
                "databases, one row per kinase, site symbol with residue, publication "
                "and attributed database"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                "where": "regexp_matches(substrate_site, '^[^_]+_[A-Za-z]+[0-9]+$')",
            },
            members={
                "kea_kinase_substrates": "kinase_substrate__kinase_substrate_phospho-site_level_pmid_resource_database.txt"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the kinase-substrate pairs the resource states, with the residue "
                "each one modifies, so a consumer can follow which enzymes act on a "
                "protein and at which residue.",
                limitations=(
                    Limitation(
                        "The resource collects the pairs from several databases and "
                        "names the one it took each row from; the graph reads the pair "
                        "and the residue, not the publication."
                    ),
                    Limitation(
                        "The molecules are named by gene symbol, not by an accession, "
                        "so the modified protein is keyed in the symbol system."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one kinase, one substrate site and the residue it "
                    "states."
                ),
            ),
        ),
    )
