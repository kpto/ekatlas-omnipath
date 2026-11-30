"""The metabolite database identifier mapping asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "ramp"


class Ramp(Asset):

    options = AssetOptions(
        name="ramp",
        version="unversioned",
        profile=AssetProfile(
            subject="metabolites and the identifiers they carry",
            coverage=(
                "the resource's metabolites and the chemical identifiers its property "
                "table states in the HMDB and ChEBI systems"
            ),
            authority=AssetAuthority.DERIVED,
            basis="the resource's database, one row per metabolite and identifier",
        ),
        layout=AssetLayout(
            kind="sqlite",
            locator=str(SOURCES),
            format="sqlite_query",
            properties={
                "query": (
                    "SELECT DISTINCT ramp_id AS ramp_id, "
                    "lower(chem_source_id) AS identifier "
                    "FROM chem_props "
                    "WHERE lower(chem_source_id) LIKE 'hmdb:%' "
                    "OR lower(chem_source_id) LIKE 'chebi:%'"
                ),
            },
            members={"ramp_identifiers": "github_sqlite_v3.0.7__RaMP_SQLite_v3.0.7.sqlite.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read which chemical identifier the resource states for its metabolites, "
                "so a consumer holding either the resource's key or the chemical "
                "identifier can reach the other.",
                limitations=(
                    Limitation(
                        "The resource states names in its synonym table and identifiers in "
                        "its property table; the graph reads the identifiers of two "
                        "systems and not the names."
                    ),
                    Limitation(
                        "A metabolite can carry several identifiers of one system, so one "
                        "metabolite appears once per identifier."
                    ),
                ),
            ),
            claims=(Claim("One row is one metabolite and one chemical identifier."),),
        ),
    )
