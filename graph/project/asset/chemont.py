"""The chemical taxonomy asset of one vocabulary."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "chemont"


class Chemont(Asset):

    options = AssetOptions(
        name="chemont",
        version="2_1",
        profile=AssetProfile(
            subject="the controlled vocabulary of chemical classes",
            coverage="the terms that name chemical classes, with the first parent each one states",
            authority=AssetAuthority.REFERENCE,
            basis=(
                "the vocabulary's own file, shipped inside an archive, one term per "
                "identifier"
            ),
        ),
        layout=AssetLayout(
            kind="obo",
            locator=str(SOURCES),
            format="obo",
            properties={"member": "ChemOnt_2_1.obo"},
            members={"chemont_terms": "ChemOnt_2_1.obo.zip__ChemOnt_2_1.obo.zip"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the vocabulary of chemical classes, so a consumer can read what a "
                "class identifier means rather than a bare identifier.",
                limitations=(
                    Limitation(
                        "The file states each term's identifier, name and first parent; "
                        "the graph reads those three and not the definition, synonyms or "
                        "other parents."
                    ),
                    Limitation(
                        "The vocabulary is not yet linked to the chemistry records the "
                        "graph holds, so its terms are readable but unconnected."
                    ),
                ),
            ),
            claims=(Claim("One row is one term the vocabulary defines."),),
        ),
    )
