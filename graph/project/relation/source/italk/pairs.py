"""The ligand-receptor rows, as the workspace object states them."""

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

from project.asset.italk import Italk


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ItalkPairs(SourceRelation[Italk]):
    options = SourceRelationOptions(
        name="italk_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand and receptor the resource states",
                identity=("pair_name",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-receptor pairs the resource states, one row per "
                    "pair, with the approved symbols it writes for both sides.",
                    limitations=(
                        Limitation(
                            "A pair is the resource's own curation; the graph keeps "
                            "the pair and not the classification."
                        ),
                    ),
                ),
            ),
        ),
    )

    pair_name: Field[str] = field(
        definition=_text(
            "The pair as one token of the ligand's and receptor's symbols.",
            "The row states no pair token.",
        ),
        meaning=Omitted,
    )
    ligand_approvedsymbol: Field[str] = field(
        definition=_text(
            "The ligand's approved gene symbol.",
            "The row states no ligand symbol.",
        ),
        meaning=Omitted,
    )
    receptor_approvedsymbol: Field[str] = field(
        definition=_text(
            "The receptor's approved gene symbol.",
            "The row states no receptor symbol.",
        ),
        meaning=Omitted,
    )
    classification: Field[str] = field(
        definition=_text(
            "The classification the resource states for the pair.",
            "The row states no classification.",
        ),
        meaning=Omitted,
    )
