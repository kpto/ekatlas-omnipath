"""The ligand-receptor interactions a neurotransmission resource states."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "neuronchat"


class Neuronchat(Asset):

    options = AssetOptions(
        name="neuronchat",
        version="unversioned",
        profile=AssetProfile(
            subject="curated neurotransmission ligand-receptor interactions",
            coverage=(
                "the human interactions of the resource, each naming the molecules "
                "that contribute the ligand and the receptor subunits it pairs them "
                "with, with the interaction and ligand types"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource shipped as one serialised R object holding a "
                "named list, one element per interaction"
            ),
        ),
        layout=AssetLayout(
            kind="rdata",
            locator=str(SOURCES),
            format="rdata",
            properties={"frames": "1"},
            members={
                "neuronchat_interactions": (
                    "neuronchat_interactions_human.rda__interactionDB_human.rda"
                )
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the neurotransmission interactions a curated resource states, "
                "one row per interaction, with the molecules that contribute the "
                "ligand and the receptor subunits, so the ligand-receptor layer can "
                "count them.",
                limitations=(
                    Limitation(
                        "The resource states several molecules that contribute the "
                        "ligand, such as the enzymes that produce a neurotransmitter, "
                        "and the graph reads each as a ligand; a relation states the "
                        "pair against each contributor, which is a weaker claim than "
                        "the resource's."
                    ),
                    Limitation(
                        "The resource ships one object per organism; the graph reads "
                        "the human object and leaves the mouse object."
                    ),
                    Limitation(
                        "The resource states a coefficient, an activator, an "
                        "inhibitor and interacting proteins with each interaction; the "
                        "graph reads the pair and its type only."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One element is one interaction of a ligand contributor and a "
                    "receptor subunit that the resource records."
                ),
            ),
        ),
    )
