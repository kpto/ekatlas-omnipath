"""The interaction ontology asset: the vocabulary interaction rows are written in."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "psi_mi"


class PsiMi(Asset):

    options = AssetOptions(
        name="psi_mi",
        version="unversioned",
        profile=AssetProfile(
            subject="the controlled vocabulary of molecular interactions",
            coverage="the terms that name interaction types and detection methods",
            authority=AssetAuthority.REFERENCE,
            basis="the standard's own ontology file, one term per identifier",
        ),
        layout=AssetLayout(
            kind="obo",
            locator=str(SOURCES),
            format="obo",
            members={"terms": "psi-mi.obo__psi-mi.obo"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the vocabulary a source writes its interaction types and "
                "detection methods in, so a consumer can read what a term means "
                "rather than a bare identifier.",
                limitations=(
                    Limitation(
                        "The file states each term's identifier, name and first "
                        "parent; the graph reads those three and not the definition, "
                        "the synonyms or the other parents."
                    ),
                    Limitation(
                        "A term being defined is not a claim that any source used it; "
                        "usage is stated on the relation that carries the identifier."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one term the vocabulary defines."),
            ),
        ),
    )
