"""The curated ligand-target interaction asset of a pharmacology resource."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "gtp"


class Gtp(Asset):

    options = AssetOptions(
        name="gtp",
        version="unversioned",
        profile=AssetProfile(
            subject="ligand to target interactions, with the action the resource records",
            coverage=(
                "the resource's interactions whose target is a human protein with an "
                "accession, one row per ligand, target, action type and recorded action"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated pharmacology resource, one row per ligand, target, action "
                "and affinity record, with a version line before the header"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                "all_varchar": "true",
                # The first line states the release, not a header.
                "skip": "1",
                "where": (
                    "target_species = 'Human' AND target_uniprot_id <> '' "
                    "AND ligand_id <> ''"
                ),
            },
            members={"gtp_interactions": "interactions__interactions.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the interactions the resource records between a ligand and a "
                "human target, so a consumer can follow what a ligand is recorded to "
                "act on and in what way.",
                limitations=(
                    Limitation(
                        "The resource also states the ligand table and the target and "
                        "family table; the graph reads the interaction table only."
                    ),
                    Limitation(
                        "The rows mix species; the graph reads the human ones, because "
                        "an action recorded for a rat orthologue is not recorded for "
                        "the human protein."
                    ),
                    Limitation(
                        "A row may record an affinity measurement; the graph reads the "
                        "ligand, the target, the type and the action, not the affinity."
                    ),
                    Limitation(
                        "Another resource the graph reads re-exports this one's "
                        "interactions, so a pair can be stated twice under two ligand "
                        "identifier systems."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one ligand, target, action type, action and affinity "
                    "record the resource states."
                ),
            ),
        ),
    )
