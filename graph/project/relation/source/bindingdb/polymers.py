"""The polymer and accession rows, as the resource states them."""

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

from project.asset.bindingdb import BindingDb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class BindingDbPolymers(SourceRelation[BindingDb]):
    options = SourceRelationOptions(
        name="polymers",
        contract=Contract(
            definition=Definition(
                grain="one row per polymer identifier and the accession it names",
                identity=("polymerid",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the polymer identifiers the resource names and the accession "
                    "each one corresponds to.",
                    limitations=(
                        Limitation(
                            "A row is a cross-reference the resource publishes, not an "
                            "observation."
                        ),
                    ),
                ),
            ),
        ),
    )

    polymerid: Field[str] = field(
        definition=_text(
            "The resource's own identifier for the polymer.",
            "The row states no polymer identifier.",
        ),
        meaning=Omitted,
    )
    uniprot: Field[str] = field(
        definition=_text(
            "The UniProt accession the polymer corresponds to.",
            "The row names no accession.",
        ),
        meaning=Omitted,
    )
    bindingdb_name: Field[str] = field(
        definition=_text(
            "The name the resource writes for the polymer.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
