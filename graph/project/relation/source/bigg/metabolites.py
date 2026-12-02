"""The metabolite rows, as the table states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.bigg import Bigg


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class BiggMetabolites(SourceRelation[Bigg]):
    options = SourceRelationOptions(
        name="bigg_metabolites",
        contract=Contract(
            definition=Definition(
                grain="one row per metabolite the collection names",
                identity=("bigg_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the metabolites the collection names, one row per metabolite "
                    "with its identifiers and its packed list of links.",
                    limitations=(
                        Limitation(
                            "A row's limits are one packed text value; a relation states "
                            "them, not this decode."
                        ),
                    ),
                ),
            ),
        ),
    )

    bigg_id: Field[str] = field(
        definition=_text("The metabolite's identifier.", "The row states none."),
        meaning=Omitted,
    )
    universal_bigg_id: Field[str] = field(
        definition=_text(
            "The metabolite's universal identifier.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    database_links: Field[str] = field(
        definition=_text(
            "The labelled addresses of the systems the metabolite links to.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
