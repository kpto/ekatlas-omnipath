"""The ligand-receptor pair rows, as the sheet states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.baccin2019 import Baccin2019


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class BaccinPairs(SourceRelation[Baccin2019]):
    options = SourceRelationOptions(
        name="baccin_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand and receptor pair the sheet states",
                identity=("pair_name",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-receptor pairs the sheet states, one row per "
                    "pair with each partner's mouse symbol and the resource that "
                    "carried it.",
                    limitations=(
                        Limitation(
                            "The sheet states each partner as a mouse symbol; the "
                            "graph reads the symbol as stated."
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
    ligand_mouse: Field[str] = field(
        definition=_text(
            "The ligand's mouse symbol.",
            "The row states no ligand symbol.",
        ),
        meaning=Omitted,
    )
    receptor_mouse: Field[str] = field(
        definition=_text(
            "The receptor's mouse symbol.",
            "The row states no receptor symbol.",
        ),
        meaning=Omitted,
    )
    source: Field[str] = field(
        definition=_text(
            "The resource the pair was carried from.",
            "The row states no source.",
        ),
        meaning=Omitted,
    )
    reference_pmid_kegg: Field[str] = field(
        definition=_text(
            "The publications or pathways the row cites.",
            "The row cites no reference.",
        ),
        meaning=Omitted,
    )
