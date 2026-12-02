"""The ligand-receptor rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.icellnet import Icellnet


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class IcellnetPairs(SourceRelation[Icellnet]):
    options = SourceRelationOptions(
        name="icellnet_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand-receptor pair the resource states",
                identity=("reference", "ligand_1", "receptor_1"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pairs the resource states, one row per pair, with the "
                    "subunit symbols of each side and the reference it cites.",
                    limitations=(
                        Limitation(
                            "A side may name several subunits in separate columns; a "
                            "column the row leaves empty states no subunit."
                        ),
                    ),
                ),
            ),
        ),
    )

    ligand_1: Field[str] = field(
        name="ligand_1",
        definition=_text("The first ligand subunit's symbol.", "The row states none."),
        meaning=Omitted,
    )
    ligand_2: Field[str] = field(
        name="ligand_2",
        definition=_text("The second ligand subunit's symbol.", "The row states none."),
        meaning=Omitted,
    )
    ligand_3: Field[str] = field(
        name="ligand_3",
        definition=_text("The third ligand subunit's symbol.", "The row states none."),
        meaning=Omitted,
    )
    ligand_4: Field[str] = field(
        name="ligand_4",
        definition=_text("The fourth ligand subunit's symbol.", "The row states none."),
        meaning=Omitted,
    )
    receptor_1: Field[str] = field(
        name="receptor_1",
        definition=_text("The first receptor subunit's symbol.", "The row states none."),
        meaning=Omitted,
    )
    receptor_2: Field[str] = field(
        name="receptor_2",
        definition=_text("The second receptor subunit's symbol.", "The row states none."),
        meaning=Omitted,
    )
    receptor_3: Field[str] = field(
        name="receptor_3",
        definition=_text("The third receptor subunit's symbol.", "The row states none."),
        meaning=Omitted,
    )
    receptor_4: Field[str] = field(
        name="receptor_4",
        definition=_text("The fourth receptor subunit's symbol.", "The row states none."),
        meaning=Omitted,
    )
    receptor_5: Field[str] = field(
        name="receptor_5",
        definition=_text("The fifth receptor subunit's symbol.", "The row states none."),
        meaning=Omitted,
    )
    reference: Field[str] = field(
        definition=_text(
            "The publication identifier the resource cites.",
            "The row cites no reference.",
        ),
        meaning=Omitted,
    )
