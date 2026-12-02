"""The entity-pair rows, as the map states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.acsn_ppi import AcsnPpi


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class AcsnPpiRows(SourceRelation[AcsnPpi]):
    options = SourceRelationOptions(
        name="acsn_ppi_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per entity pair the map states",
                identity=("interactor_a", "interactor_b", "interaction_type", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the entity pairs the map relates, one row per pair, with the "
                    "interaction type and the publications.",
                    limitations=(
                        Limitation(
                            "A row names entities, not genes; a relation resolves each "
                            "name to the genes it stands for."
                        ),
                    ),
                ),
            ),
        ),
    )

    interactor_a: Field[str] = field(
        definition=_text("The first entity's name.", "The row states none."),
        meaning=Omitted,
    )
    interaction_type: Field[str] = field(
        definition=_text(
            "The interaction type the map assigns the pair.",
            "The row states no type.",
        ),
        meaning=Omitted,
    )
    interactor_b: Field[str] = field(
        definition=_text("The second entity's name.", "The row states none."),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The publications the row cites, as a list.",
            "The row cites none.",
        ),
        meaning=Omitted,
    )
