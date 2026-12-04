"""The chemical cross-references a metabolite reconciliation hub states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "metanetx"


class Metanetx(Asset):

    options = AssetOptions(
        name="metanetx",
        version="4.5",
        profile=AssetProfile(
            subject="the chemical cross-references a metabolite reconciliation hub states",
            coverage=(
                "one row per identifier the hub reconciles, with the source system's "
                "identifier, the hub's identifier and the name it states"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a metabolite reconciliation hub shipped as one delimited table, one "
                "row per reconciled identifier below a licence header"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file states no field header; the licence header ends at the
                # #source line, and the fields are fixed by their position.
                "header": "false",
                "skip": "389",
                "all_varchar": "true",
                # The hub states many source systems; the graph reads the ones it
                # already keys a molecule by and leaves the rest.
                "where": (
                    "lower(split_part(external, ':', 1)) "
                    "IN ('chebi', 'hmdb', 'lipidmaps')"
                ),
            },
            members={
                "metanetx_cross_references": "chem_xref__chem_xref.tsv"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the identifier pairs the hub states, one row per reconciled "
                "identifier, so a consumer can resolve a compound's identifier in one "
                "system onto the hub's identifier and the other systems it reconciles.",
                limitations=(
                    Limitation(
                        "The hub reconciles many source systems; the graph reads the "
                        "chemical ontology, the metabolome and the lipid systems and "
                        "leaves the rest."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one source-system identifier, the hub's identifier and "
                    "the name the hub states."
                ),
            ),
        ),
    )
