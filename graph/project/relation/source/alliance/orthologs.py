"""The ortholog rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.alliance import Alliance


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class AllianceOrthologRows(SourceRelation[Alliance]):
    options = SourceRelationOptions(
        name="alliance_ortholog_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per ortholog pair the file states",
                identity=("gene_1_symbol", "gene_2_symbol", "gene_1_speciesname", "gene_2_speciesname"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ortholog pairs the file states, one row per pair with "
                    "each gene's symbol and species.",
                    limitations=(
                        Limitation(
                            "A row states the pair once, from the first gene to the "
                            "second; the graph reads both orientations in a relation."
                        ),
                    ),
                ),
            ),
        ),
    )

    gene_1_symbol: Field[str] = field(
        definition=_text(
            "The first gene's symbol.",
            "The row states no first symbol.",
        ),
        meaning=Omitted,
    )
    gene_1_speciesname: Field[str] = field(
        definition=_text(
            "The first gene's species.",
            "The row states no first species.",
        ),
        meaning=Omitted,
    )
    gene_2_symbol: Field[str] = field(
        definition=_text(
            "The second gene's symbol.",
            "The row states no second symbol.",
        ),
        meaning=Omitted,
    )
    gene_2_speciesname: Field[str] = field(
        definition=_text(
            "The second gene's species.",
            "The row states no second species.",
        ),
        meaning=Omitted,
    )
    algorithmsmatch: Field[str] = field(
        definition=_text(
            "The number of algorithms that support the pair.",
            "The row states no algorithm count.",
        ),
        meaning=Omitted,
    )
    isbestscore: Field[str] = field(
        definition=_text(
            "Whether the pair is the first gene's best score.",
            "The row states nothing here.",
        ),
        meaning=Omitted,
    )
    isbestrevscore: Field[str] = field(
        definition=_text(
            "Whether the pair is the second gene's best score.",
            "The row states nothing here.",
        ),
        meaning=Omitted,
    )
