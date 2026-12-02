"""The non-coding RNA action rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.ncrdeathdb import NcRDeathDb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class NcRDeathDbTargets(SourceRelation[NcRDeathDb]):
    options = SourceRelationOptions(
        name="ncrdeath_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per RNA, gene, effect and reference",
                identity=("mirna_symbol", "gene_symbol", "action_mode", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the actions the resource reports, one row per RNA, gene, "
                    "effect and reference.",
                    limitations=(
                        Limitation(
                            "A row is a curated reading of a publication and states no "
                            "mechanism."
                        ),
                    ),
                ),
            ),
        ),
    )

    mirna_symbol: Field[str] = field(
        definition=_text(
            "The non-coding RNA's name as the source writes it.",
            "The row states no RNA.",
        ),
        meaning=Omitted,
    )
    rna_category: Field[str] = field(
        name="rna_category",
        definition=_text(
            "The kind of non-coding RNA the row states.",
            "The row states no kind.",
        ),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        definition=_text(
            "The target gene's symbol as the source writes it.",
            "The row states no target.",
        ),
        meaning=Omitted,
    )
    action_mode: Field[str] = field(
        definition=_text(
            "The effect the source reports for the pair.",
            "The row reports no effect.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The publication identifier the source records.",
            "The row gives no reference.",
        ),
        meaning=Omitted,
    )
    tax_id: Field[str] = field(
        definition=_text(
            "The organism identifier the row records.",
            "The row records no organism.",
        ),
        meaning=Omitted,
    )
