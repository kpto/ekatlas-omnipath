"""The microRNA-target rows, as the file states them."""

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

from project.asset.mirdeathdb import MirDeathDb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MirDeathDbTargets(SourceRelation[MirDeathDb]):
    options = SourceRelationOptions(
        name="mirna_target_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per microRNA, target gene and reference",
                identity=("mirna_symbol", "gene_symbol", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the microRNA-target interactions the resource states, one "
                    "row per microRNA, target gene and reference.",
                    limitations=(
                        Limitation(
                            "A row is the curators' reading of one publication and "
                            "names the microRNA by the symbol they wrote."
                        ),
                    ),
                ),
            ),
        ),
    )

    mirna_symbol: Field[str] = field(
        definition=_text(
            "The microRNA's name as the source writes it.",
            "The source states no microRNA.",
        ),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        definition=_text(
            "The target's gene symbol as the source writes it.",
            "The source states no target.",
        ),
        meaning=Omitted,
    )
    action_mode: Field[str] = field(
        definition=_text(
            "The effect the source reports for the pair.",
            "The source reports no effect.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The publication identifier the source records.",
            "The source gives no reference.",
        ),
        meaning=Omitted,
    )
    tax_id: Field[str] = field(
        definition=_text(
            "The organism identifier the source records.",
            "The source records no organism.",
        ),
        meaning=Omitted,
    )
