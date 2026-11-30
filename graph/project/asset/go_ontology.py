"""The gene ontology asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "go"


class GoOntology(Asset):

    options = AssetOptions(
        name="go_ontology",
        version="unversioned",
        profile=AssetProfile(
            subject="the controlled vocabulary of gene function",
            coverage="the terms that name molecular functions, processes and components",
            authority=AssetAuthority.REFERENCE,
            basis="the ontology's own file, one term per identifier",
        ),
        layout=AssetLayout(
            kind="obo",
            locator=str(SOURCES),
            format="obo",
            properties={"where": "term_id LIKE 'GO:%'"},
            members={"go_terms": "url__go.obo"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the vocabulary the function annotations are written in, so a "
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
