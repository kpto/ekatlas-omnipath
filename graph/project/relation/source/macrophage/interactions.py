"""The interaction rows, as the map states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.macrophage import Macrophage


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MacrophageRows(SourceRelation[Macrophage]):
    options = SourceRelationOptions(
        name="macrophage_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction the map records",
                identity=("interaction_no",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interaction rows the map states, one row per pair, with "
                    "the partners, the kind, the location and the reference.",
                    limitations=(
                        Limitation(
                            "The sheet states a two-row header with repeated names, so "
                            "the columns are fixed by a declared header.",
                        ),
                    ),
                ),
            ),
        ),
    )

    interaction_no: Field[str] = field(
        name="interaction_no",
        definition=_text(
            "The map's own row number.",
            "The row states no number.",
        ),
        meaning=Omitted,
    )
    gene_a: Field[str] = field(
        name="gene_a",
        definition=_text(
            "The first partner's symbol cell as the map writes it.",
            "The row states no first partner.",
        ),
        meaning=Omitted,
    )
    gene_b: Field[str] = field(
        name="gene_b",
        definition=_text(
            "The second partner's symbol cell as the map writes it.",
            "The row states no second partner.",
        ),
        meaning=Omitted,
    )
    interaction_type: Field[str] = field(
        name="interaction_type",
        definition=_text(
            "The kind the map states for the pair.",
            "The row states no kind.",
        ),
        meaning=Omitted,
    )
    interaction_location: Field[str] = field(
        name="interaction_location",
        definition=_text(
            "The location the map states for the pair.",
            "The row states no location.",
        ),
        meaning=Omitted,
    )
    pubmed_id: Field[str] = field(
        name="pubmed_id",
        definition=_text(
            "The publication the map cites.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
