"""The ligand-receptor rows, as the serialised object states them."""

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

from project.asset.celltalkdb import CellTalkDb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CellTalkPairs(SourceRelation[CellTalkDb]):
    options = SourceRelationOptions(
        name="celltalk_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand and receptor the resource states",
                identity=("lr_pair",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-receptor pairs the resource states, one row per "
                    "pair, with the symbols it writes for both sides.",
                    limitations=(
                        Limitation(
                            "A pair is the resource's own curation of a publication; "
                            "the graph keeps the pair and not the reference."
                        ),
                    ),
                ),
            ),
        ),
    )

    lr_pair: Field[str] = field(
        definition=_text(
            "The pair as one token of the ligand's and receptor's symbols.",
            "The row states no pair token.",
        ),
        meaning=Omitted,
    )
    ligand_gene_symbol: Field[str] = field(
        definition=_text(
            "The ligand's gene symbol.",
            "The row states no ligand symbol.",
        ),
        meaning=Omitted,
    )
    receptor_gene_symbol: Field[str] = field(
        definition=_text(
            "The receptor's gene symbol.",
            "The row states no receptor symbol.",
        ),
        meaning=Omitted,
    )
    evidence: Field[str] = field(
        definition=_text(
            "The identifier the resource records as evidence.",
            "The row records no evidence.",
        ),
        meaning=Omitted,
    )
