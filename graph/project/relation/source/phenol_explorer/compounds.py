"""The compound rows, as the table states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.phenol_explorer import PhenolExplorer


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PhenolCompoundRows(SourceRelation[PhenolExplorer]):
    options = SourceRelationOptions(
        name="phenol_compound_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per compound the table states",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the compounds the table states, one row per compound with the "
                    "ChEBI and PubChem identifiers it gives.",
                    limitations=(
                        Limitation(
                            "Some compounds state no ChEBI or PubChem identifier; the "
                            "relation keeps the rows that state both."
                        ),
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=_text(
            "The resource's own identifier for the compound.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    chebi_id: Field[str] = field(
        definition=_text(
            "The compound's ChEBI identifier.",
            "The row states no ChEBI identifier.",
        ),
        meaning=Omitted,
    )
    pubchem_compound_id: Field[str] = field(
        definition=_text(
            "The compound's PubChem identifier.",
            "The row states no PubChem identifier.",
        ),
        meaning=Omitted,
    )
