"""The localization reference rows, as the document states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.locate import Locate


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class LocateRows(SourceRelation[Locate]):
    options = SourceRelationOptions(
        name="locate_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per reference element the document states",
                identity=("pmid", "source_name", "accn", "location"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the localization references the document states, one row per "
                    "reference with the source it cites, the accession and the location.",
                    limitations=(
                        Limitation(
                            "A reference states its source and accession together; the "
                            "graph reads the reference from UniProt and leaves the "
                            "references from other sources."
                        ),
                    ),
                ),
            ),
        ),
    )

    pmid: Field[str] = field(
        definition=_text(
            "The publication the reference cites.",
            "The reference cites no publication.",
        ),
        meaning=Omitted,
    )
    source_name: Field[str] = field(
        definition=_text(
            "The source the reference cites.",
            "The reference cites no source.",
        ),
        meaning=Omitted,
    )
    accn: Field[str] = field(
        definition=_text(
            "The accession the source states.",
            "The reference states no accession.",
        ),
        meaning=Omitted,
    )
    location: Field[str] = field(
        definition=_text(
            "The location the reference states.",
            "The reference states no location.",
        ),
        meaning=Omitted,
    )
    goid: Field[str] = field(
        definition=_text(
            "The location's vocabulary identifier.",
            "The reference states no identifier.",
        ),
        meaning=Omitted,
    )
