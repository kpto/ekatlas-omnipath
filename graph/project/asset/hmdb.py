"""The metabolites a metabolomics resource states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "hmdb"


class Hmdb(Asset):

    options = AssetOptions(
        name="hmdb",
        version="5.0",
        profile=AssetProfile(
            subject="the metabolites a metabolomics resource states",
            coverage=(
                "one row per metabolite, with its identifier, its name and the "
                "identifiers it states in other chemical databases"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a metabolite resource shipped as one XML document inside an archive, "
                "one metabolite element per record"
            ),
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "metabolite",
                "children": (
                    "accession=accession,"
                    "name=name,"
                    "chebi=chebi_id,"
                    "kegg=kegg_id,"
                    "pubchem=pubchem_compound_id,"
                    "inchikey=inchikey,"
                    "drugbank=drugbank_id"
                ),
                "member": "hmdb_metabolites.xml",
            },
            members={
                "hmdb_metabolites": "metabolites__hmdb_metabolites.zip"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the metabolites the resource states, one row per metabolite "
                "with the identifiers it carries in the other chemical databases, so "
                "a consumer can resolve a metabolite onto the identifiers a resource "
                "states for it.",
                limitations=(
                    Limitation(
                        "The document states many more fields per metabolite; the "
                        "graph reads its own identifier, its name and the chemical "
                        "identifiers it cross-references."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one metabolite, with its identifier, name and the "
                    "identifiers it states in other chemical databases."
                ),
            ),
        ),
    )
