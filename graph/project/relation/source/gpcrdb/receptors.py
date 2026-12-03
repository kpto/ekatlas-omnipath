"""The receptor rows, as the listing states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.gpcrdb import Gpcrdb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class GpcrdbReceptors(SourceRelation[Gpcrdb]):
    options = SourceRelationOptions(
        name="gpcrdb_receptors",
        contract=Contract(
            definition=Definition(
                grain="one row per receptor the listing states",
                identity=("uniprot",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the receptors the listing states, one row per receptor with "
                    "its family, name, symbol, gene identifier and accession.",
                    limitations=(
                        Limitation(
                            "The listing states the human, mouse and rat parts on one "
                            "quoted record; the fields are fixed by their position."
                        ),
                    ),
                ),
            ),
        ),
    )

    family_id: Field[str] = field(
        definition=_text(
            "The resource's identifier for the family.",
            "The row states no family identifier.",
        ),
        meaning=Omitted,
    )
    family: Field[str] = field(
        definition=_text(
            "The family the resource places the receptor in.",
            "The row states no family.",
        ),
        meaning=Omitted,
    )
    receptor: Field[str] = field(
        definition=_text(
            "The receptor's name.",
            "The row states no receptor name.",
        ),
        meaning=Omitted,
    )
    entrez: Field[str] = field(
        definition=_text(
            "The receptor's identifier in the gene system.",
            "The row states no gene identifier.",
        ),
        meaning=Omitted,
    )
    symbol: Field[str] = field(
        definition=_text(
            "The receptor's gene symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    uniprot: Field[str] = field(
        definition=_text(
            "The receptor's accession.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
