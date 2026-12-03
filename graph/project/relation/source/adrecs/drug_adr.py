"""The adverse-reaction rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.adrecs import Adrecs


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class AdrecsDrugAdr(SourceRelation[Adrecs]):
    options = SourceRelationOptions(
        name="adrecs_drug_adr",
        contract=Contract(
            definition=Definition(
                grain="one row per drug and adverse-reaction term",
                identity=("drug_id", "adr_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the adverse-reaction rows the resource states, one row per "
                    "drug and term, with the identifiers it writes for both.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own record and states no "
                            "frequency, severity or reference.",
                        ),
                    ),
                ),
            ),
        ),
    )

    drug_id: Field[str] = field(
        name="drug_id",
        definition=_text(
            "The drug's identifier.",
            "The row states no drug.",
        ),
        meaning=Omitted,
    )
    drug_name: Field[str] = field(
        name="drug_name",
        definition=_text(
            "The drug's name as the resource writes it.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
    adr_id: Field[str] = field(
        name="adr_id",
        definition=_text(
            "The adverse-reaction term's identifier.",
            "The row states no term identifier.",
        ),
        meaning=Omitted,
    )
    adr_term: Field[str] = field(
        name="adr_term",
        definition=_text(
            "The adverse-reaction term's name.",
            "The row states no term name.",
        ),
        meaning=Omitted,
    )
