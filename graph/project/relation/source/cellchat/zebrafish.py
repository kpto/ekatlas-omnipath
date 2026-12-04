"""The zebrafish pairs, as the serialised table states them."""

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

from project.asset.cellchat import Cellchat


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CellChatZebrafishPairs(SourceRelation[Cellchat]):
    options = SourceRelationOptions(
        name="cellchat_zebrafish_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per zebrafish ligand and receptor the resource states",
                identity=("interaction_name",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the zebrafish ligand-receptor pairs the resource states, one "
                    "row per pair, with the interaction and pathway it names.",
                    limitations=(
                        Limitation(
                            "A pair is the resource's own curation; the graph keeps the "
                            "pair and not the agonist or antagonist it states."
                        ),
                    ),
                ),
            ),
        ),
    )

    interaction_name: Field[str] = field(
        definition=_text(
            "The interaction's name as the resource writes it.",
            "The row states no interaction name.",
        ),
        meaning=Omitted,
    )
    pathway_name: Field[str] = field(
        definition=_text(
            "The pathway the resource groups the pair under.",
            "The row states no pathway.",
        ),
        meaning=Omitted,
    )
    ligand: Field[str] = field(
        definition=_text(
            "The ligand's symbol, or the members of a complex joined by underscores.",
            "The row states no ligand.",
        ),
        meaning=Omitted,
    )
    receptor: Field[str] = field(
        definition=_text(
            "The receptor's symbol, or the members of a complex joined by underscores.",
            "The row states no receptor.",
        ),
        meaning=Omitted,
    )
