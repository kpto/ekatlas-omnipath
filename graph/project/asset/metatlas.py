"""An index of metabolic-model repositories, which the graph inspects and leaves."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "metatlas"


class Metatlas(Asset):

    options = AssetOptions(
        name="metatlas",
        version="unversioned",
        profile=AssetProfile(
            subject="an index of genome-scale metabolic model repositories",
            coverage="the names of the repositories the index lists",
            authority=AssetAuthority.REFERENCE,
            basis="the resource's own index, a JSON list of repository names",
        ),
        layout=AssetLayout(kind="json", locator=str(SOURCES)),
        meaning=Meaning(
            purpose=Purpose(
                "Inspect the index a metabolic-model resource publishes, so the graph "
                "records what it states: a list of repository names and no molecule, "
                "term or relation the graph asserts.",
                limitations=(
                    Limitation(
                        "The index states repository names only, so the graph reads it "
                        "and declares no relation; the models themselves are the "
                        "repositories' own files, not this index."
                    ),
                ),
            ),
            claims=(
                Claim("The index lists the repository names of metabolic models."),
            ),
        ),
    )
