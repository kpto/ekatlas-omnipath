"""The curated protein interaction rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.hprd import Hprd


def _text(value, absence):
    return FieldDefinition(value, null_meaning=absence)


class HprdInteractions(SourceRelation[Hprd]):
    options = SourceRelationOptions(
        name="protein_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per protein pair and reference list",
                identity=("symbol_a", "symbol_b", "references"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein pairs the resource states, one row per pair and reference list.",
                    limitations=(
                        Limitation("A row is the resource's own curation; it states no direction and no effect."),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the fields are fixed by position.
    symbol_a: Field[str] = field(
        definition=_text("The first protein's gene symbol.", "The row states no first symbol."),
        meaning=Omitted,
    )
    hprd_a: Field[str] = field(
        definition=_text("The first protein's resource identifier.", "The row states none."),
        meaning=Omitted,
    )
    refseq_a: Field[str] = field(
        definition=_text("The first protein's RefSeq identifier.", "The row states none."),
        meaning=Omitted,
    )
    symbol_b: Field[str] = field(
        definition=_text("The second protein's gene symbol.", "The row states no second symbol."),
        meaning=Omitted,
    )
    hprd_b: Field[str] = field(
        definition=_text("The second protein's resource identifier.", "The row states none."),
        meaning=Omitted,
    )
    refseq_b: Field[str] = field(
        definition=_text("The second protein's RefSeq identifier.", "The row states none."),
        meaning=Omitted,
    )
    experiment: Field[str] = field(
        definition=_text("The experiment the resource records.", "The row states no experiment."),
        meaning=Omitted,
    )
    references: Field[str] = field(
        definition=_text("The publication identifiers the resource joins.", "The row gives no reference."),
        meaning=Omitted,
    )
