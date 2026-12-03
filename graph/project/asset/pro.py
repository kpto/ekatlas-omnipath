"""The protein ontology asset of one ontology resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "pro"


class Pro(Asset):

    options = AssetOptions(
        name="pro",
        version="unversioned",
        profile=AssetProfile(
            subject="the controlled vocabulary of protein forms",
            coverage=(
                "the terms that name protein forms, with the first parent each one "
                "states"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "the ontology's own reasoned file, one term per identifier; the graph "
                "reads the terms of this ontology's own namespace"
            ),
        ),
        layout=AssetLayout(
            kind="obo",
            locator=str(SOURCES),
            format="obo",
            properties={
                # The file also bundles gene and chemistry terms from other
                # vocabularies the graph already publishes; the asset reads this
                # ontology's own terms.
                "where": "term_id LIKE 'PR:%'",
            },
            members={"pro_terms": "url__pro_reasoned.obo"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the vocabulary the protein annotations are written in, so a "
                "consumer can read what a term means rather than a bare identifier.",
                limitations=(
                    Limitation(
                        "The file states each term's identifier, name and first parent; "
                        "the graph reads those three and not the definition, synonyms or "
                        "other parents."
                    ),
                    Limitation(
                        "The file bundles terms of other vocabularies; the graph reads "
                        "this ontology's own terms and not the bundled ones."
                    ),
                ),
            ),
            claims=(Claim("One row is one term the vocabulary defines."),),
        ),
    )
