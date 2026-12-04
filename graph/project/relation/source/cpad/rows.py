"""The regulation rows, as the file states them."""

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

from project.asset.cpad import Cpad


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CpadRows(SourceRelation[Cpad]):
    options = SourceRelationOptions(
        name="cpad_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per regulation the file states",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the regulations the file states, one row per statement, with "
                    "the regulator, the pathway, the direction, the cancer and the "
                    "citation.",
                    limitations=(
                        Limitation(
                            "The file states no header for the trailing blank columns "
                            "and the graph reads no such column."
                        ),
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=_text("The statement's identifier.", "The row states no identifier."),
        meaning=Omitted,
    )
    regulator: Field[str] = field(
        definition=_text(
            "The regulator's name as the file writes it.",
            "The row states no regulator.",
        ),
        meaning=Omitted,
    )
    regulator_type: Field[str] = field(
        definition=_text(
            "The kind of alteration the file states for the regulator.",
            "The row states no alteration.",
        ),
        meaning=Omitted,
    )
    pathway: Field[str] = field(
        definition=_text(
            "The pathway the file states.",
            "The row states no pathway.",
        ),
        meaning=Omitted,
    )
    pathway_category: Field[str] = field(
        definition=_text(
            "The category the file states for the pathway.",
            "The row states no category.",
        ),
        meaning=Omitted,
    )
    kegg_id: Field[str] = field(
        definition=_text(
            "The KEGG identifier the file states for the pathway.",
            "The row states no KEGG identifier.",
        ),
        meaning=Omitted,
    )
    regulation_type: Field[str] = field(
        definition=_text(
            "The direction the file states for the regulation.",
            "The row states no direction.",
        ),
        meaning=Omitted,
    )
    cancer: Field[str] = field(
        definition=_text(
            "The cancer the file states.",
            "The row states no cancer.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The citation the file states.",
            "The row states no citation.",
        ),
        meaning=Omitted,
    )
