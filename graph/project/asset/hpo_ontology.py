"""The phenotype ontology asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "hpo"


class HpoOntology(Asset):

    options = AssetOptions(
        name="hpo_ontology",
        version="unversioned",
        profile=AssetProfile(
            subject="the controlled vocabulary of human phenotypes",
            coverage="the terms that name phenotypes, with the first parent each one states",
            authority=AssetAuthority.REFERENCE,
            basis="the ontology's own file, one term per identifier",
        ),
        layout=AssetLayout(
            kind="obo",
            locator=str(SOURCES),
            format="obo",
            members={"hpo_terms": "ontology__hp.obo"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the vocabulary the phenotype annotations are written in, so a "
                "consumer can read what a term means rather than a bare identifier.",
                limitations=(
                    Limitation(
                        "The file states each term's identifier, name and first parent; "
                        "the graph reads those three and not the definition, the "
                        "synonyms or the other parents."
                    ),
                ),
            ),
            claims=(Claim("One row is one term the vocabulary defines."),),
        ),
    )
