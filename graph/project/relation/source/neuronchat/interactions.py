"""The interaction rows, as the serialised collection states them."""

from ekatlas import (
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.neuronchat import Neuronchat


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class NeuronchatInteractions(SourceRelation[Neuronchat]):
    options = SourceRelationOptions(
        name="neuronchat_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction the resource states",
                identity=("interaction_name",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the neurotransmission interactions the resource states, one "
                    "row per interaction, with the molecules that contribute the ligand "
                    "and the receptor subunits, and the interaction and ligand types.",
                    limitations=(
                        Limitation(
                            "The molecules that contribute a ligand and the receptor "
                            "subunits are held in one cell each, joined by a semicolon; "
                            "a relation takes them apart."
                        ),
                    ),
                ),
            ),
        ),
    )

    interaction_name: Field[str] = field(
        definition=_text(
            "The interaction's name as the resource writes it.",
            "The interaction states no name.",
        ),
        meaning=Omitted,
    )
    lig_contributor: Field[str] = field(
        definition=_text(
            "The gene symbols of the molecules that contribute the ligand, joined "
            "by a semicolon.",
            "The interaction states no ligand contributor.",
        ),
        meaning=Omitted,
    )
    receptor_subunit: Field[str] = field(
        definition=_text(
            "The gene symbols of the receptor subunits, joined by a semicolon.",
            "The interaction states no receptor subunit.",
        ),
        meaning=Omitted,
    )
    interaction_type: Field[str] = field(
        definition=_text(
            "The type the resource states for the interaction.",
            "The interaction states no type.",
        ),
        meaning=Omitted,
    )
    ligand_type: Field[str] = field(
        definition=_text(
            "The ligand type the resource states.",
            "The interaction states no ligand type.",
        ),
        meaning=Omitted,
    )
