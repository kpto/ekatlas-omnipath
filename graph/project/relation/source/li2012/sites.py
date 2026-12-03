"""The predicted-site rows, as the workbook states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.li2012 import Li2012


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Li2012Sites(SourceRelation[Li2012]):
    options = SourceRelationOptions(
        name="li2012_sites",
        contract=Contract(
            definition=Definition(
                grain="one row per substrate position the file states",
                identity=("substrate_family", "protein_py_positions", "tk_writers"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the predicted-site rows the file states, one row per "
                    "substrate, with its position and its predicted writer.",
                    limitations=(
                        Limitation(
                            "The substrate and its position share one cell, which the "
                            "graph separates in a relation."
                        ),
                    ),
                ),
            ),
        ),
    )

    substrate_family: Field[str] = field(
        name="substrate_family",
        definition=_text(
            "The substrate's family identifier.",
            "The row states no family.",
        ),
        meaning=Omitted,
    )
    protein_py_positions: Field[str] = field(
        name="protein_py_positions",
        definition=_text(
            "The substrate and its position, as the file joins them.",
            "The row states no site.",
        ),
        meaning=Omitted,
    )
    tk_writers: Field[str] = field(
        name="tk_writers",
        definition=_text(
            "The predicted tyrosine-kinase writer.",
            "The row states no writer.",
        ),
        meaning=Omitted,
    )
