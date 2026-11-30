"""The disease ontology asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "mondo"


class Mondo(Asset):

    options = AssetOptions(
        name="mondo",
        version="unversioned",
        profile=AssetProfile(
            subject="the controlled vocabulary of diseases",
            coverage="the terms that name diseases, with the first parent each one states",
            authority=AssetAuthority.REFERENCE,
            basis="the ontology's own file, one term per identifier",
        ),
        layout=AssetLayout(
            kind="obo",
            locator=str(SOURCES),
            format="obo",
            properties={
                # The file also defines 4,860 terms from the phenotype vocabulary,
                # which the graph already publishes from their own file; the asset
                # reads the disease terms it is about.
                "where": "term_id LIKE 'MONDO:%'",
            },
            members={"mondo_terms": "mondo.obo__mondo.obo"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the vocabulary the disease annotations are written in, so a "
                "consumer can read what a term means rather than a bare identifier.",
                limitations=(
                    Limitation(
                        "The file states each term's identifier, name and first parent; "
                        "the graph reads those three and not the definition, the "
                        "synonyms, the cross-references or the other parents."
                    ),
                ),
            ),
            claims=(Claim("One row is one term the vocabulary defines."),),
        ),
    )
