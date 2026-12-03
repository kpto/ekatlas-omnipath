"""The serum metabolite rows, as the document states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.hsm import Hsm


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class HsmMetabolites(SourceRelation[Hsm]):
    options = SourceRelationOptions(
        name="hsm_metabolites",
        contract=Contract(
            definition=Definition(
                grain="one row per metabolite the document states",
                identity=("accession",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the metabolites the document states, one row per metabolite "
                    "with its identifier and the identifiers it carries in the other "
                    "chemical databases.",
                    limitations=(
                        Limitation(
                            "A metabolite element states many fields; the graph reads "
                            "the identifiers and the name."
                        ),
                    ),
                ),
            ),
        ),
    )

    accession: Field[str] = field(
        definition=_text(
            "The metabolite's own identifier.",
            "The element states no identifier.",
        ),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=_text(
            "The metabolite's name.",
            "The element states no name.",
        ),
        meaning=Omitted,
    )
    chebi: Field[str] = field(
        definition=_text(
            "The identifier the document states in the chemical ontology.",
            "The element states no such identifier.",
        ),
        meaning=Omitted,
    )
    kegg: Field[str] = field(
        definition=_text(
            "The identifier the document states in the pathway system.",
            "The element states no such identifier.",
        ),
        meaning=Omitted,
    )
    pubchem: Field[str] = field(
        definition=_text(
            "The identifier the document states in the compound system.",
            "The element states no such identifier.",
        ),
        meaning=Omitted,
    )
    inchikey: Field[str] = field(
        definition=_text(
            "The structure key the document states.",
            "The element states no structure key.",
        ),
        meaning=Omitted,
    )
    drugbank: Field[str] = field(
        definition=_text(
            "The identifier the document states in the drug system.",
            "The element states no such identifier.",
        ),
        meaning=Omitted,
    )
