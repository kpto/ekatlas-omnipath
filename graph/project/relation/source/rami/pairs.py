"""The ligand-receptor pair rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.rami import Rami


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class RamiPairs(SourceRelation[Rami]):
    options = SourceRelationOptions(
        name="rami_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand and receptor pair the file states",
                identity=("pair_name",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-receptor pairs the file states, one row per pair "
                    "with the ligand's and the receptor's approved symbols.",
                    limitations=(
                        Limitation(
                            "The file aggregates several databases and states which one "
                            "carried each pair; the graph reads the pair and leaves the "
                            "evidence columns."
                        ),
                    ),
                ),
            ),
        ),
    )

    pair_name: Field[str] = field(
        definition=_text(
            "The resource's own name for the pair.",
            "The row states no pair name.",
        ),
        meaning=Omitted,
    )
    ligand_approvedsymbol: Field[str] = field(
        definition=_text(
            "The ligand's approved symbol.",
            "The row states no ligand symbol.",
        ),
        meaning=Omitted,
    )
    receptor_approvedsymbol: Field[str] = field(
        definition=_text(
            "The receptor's approved symbol.",
            "The row states no receptor symbol.",
        ),
        meaning=Omitted,
    )
