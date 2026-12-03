"""The drug rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.cancerdrugs_db import CancerDrugsDb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CancerdrugsRows(SourceRelation[CancerDrugsDb]):
    options = SourceRelationOptions(
        name="cancerdrugs_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per drug the resource lists",
                identity=("product",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the drug rows the resource states, one row per drug, with its "
                    "identifiers, its indications and its target list.",
                    limitations=(
                        Limitation(
                            "The target list is one text value in the file's order; the "
                            "graph expands it in a relation, not here."
                        ),
                    ),
                ),
            ),
        ),
    )

    product: Field[str] = field(
        definition=_text(
            "The drug's name as the resource writes it.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
    drugbank_id: Field[str] = field(
        name="drugbank_id",
        definition=_text(
            "The drug's identifier cell, which the resource writes as a link.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    targets: Field[str] = field(
        definition=_text(
            "The genes the resource lists, as it separates them.",
            "The row lists no target.",
        ),
        meaning=Omitted,
    )
