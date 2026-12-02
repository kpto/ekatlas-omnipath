"""The controlled vocabulary of chemical entities."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "chebi"


class Chebi(Asset):

    options = AssetOptions(
        name="chebi",
        version="unversioned",
        profile=AssetProfile(
            subject="the controlled vocabulary of chemical entities",
            coverage="the terms that name chemical entities, with the first parent each one states",
            authority=AssetAuthority.REFERENCE,
            basis="the ontology's own file, one term per identifier",
        ),
        layout=AssetLayout(
            kind="obo",
            locator=str(SOURCES),
            format="obo",
            members={"chebi_terms": "chebi.obo.gz__chebi.obo.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the vocabulary the chemical identifiers in this graph are "
                "written in, so a consumer can read what a term means rather than a "
                "bare identifier.",
                limitations=(
                    Limitation(
                        "The file states each term's identifier, name and first parent; "
                        "the graph reads those three and not the definition, the "
                        "synonyms, the cross-references or the other parents."
                    ),
                    Limitation(
                        "The file is large and states every chemical entity it "
                        "catalogues, most of which no relation in this graph names."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one term the vocabulary defines, with the identifier, "
                    "the name and the first parent it states."
                ),
            ),
        ),
    )
