"""The compound rows, as the download states them."""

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

from project.asset.macdb_metabolites import Macdb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MacdbMetabolites(SourceRelation[Macdb]):
    options = SourceRelationOptions(
        name="macdb_metabolites",
        contract=Contract(
            definition=Definition(
                grain="one row per compound row the download states",
                identity=("line",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the compound rows the download states, one row per compound "
                    "row, with the name, the PubChem identifier and the group.",
                    limitations=(
                        Limitation(
                            "The download states no key, so a row is identified by its "
                            "position among the compound rows; a reordered file moves it."
                        ),
                    ),
                ),
            ),
        ),
    )

    line: Field[str] = field(
        definition=_text(
            "The row's position among the compound rows.",
            "The row states no position.",
        ),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=_text(
            "The compound's name as the resource writes it.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
    pubchem_cid: Field[str] = field(
        definition=_text(
            "The compound's PubChem identifier.",
            "The row states no compound identifier.",
        ),
        meaning=Omitted,
    )
    group: Field[str] = field(
        definition=_text(
            "The group the resource places the compound in.",
            "The row states no group.",
        ),
        meaning=Omitted,
    )
