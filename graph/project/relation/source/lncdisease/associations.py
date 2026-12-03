"""The association rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.lncdisease import Lncdisease


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class LncdiseaseRows(SourceRelation[Lncdisease]):
    options = SourceRelationOptions(
        name="lncdisease_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per association the file states",
                identity=("index",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the associations the file states, one row per long non-coding "
                    "RNA and gene with the kind and the organism.",
                    limitations=(
                        Limitation(
                            "The file states no header, so the fields are fixed by their "
                            "position on each row."
                        ),
                    ),
                ),
            ),
        ),
    )

    index: Field[str] = field(
        definition=_text(
            "The row's own index.",
            "The row states no index.",
        ),
        meaning=Omitted,
    )
    lncrna: Field[str] = field(
        definition=_text(
            "The long non-coding RNA the row names.",
            "The row names no RNA.",
        ),
        meaning=Omitted,
    )
    gene: Field[str] = field(
        definition=_text(
            "The gene the row associates with the RNA.",
            "The row names no gene.",
        ),
        meaning=Omitted,
    )
    interaction_type: Field[str] = field(
        definition=_text(
            "The kind of interaction the file states.",
            "The row states no kind.",
        ),
        meaning=Omitted,
    )
    interaction_class: Field[str] = field(
        definition=_text(
            "The class the file states for the association.",
            "The row states no class.",
        ),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=_text(
            "The free text the file states for the association.",
            "The row states no description.",
        ),
        meaning=Omitted,
    )
    organism: Field[str] = field(
        definition=_text(
            "The organism the file states.",
            "The row states no organism.",
        ),
        meaning=Omitted,
    )
    aliases: Field[str] = field(
        definition=_text(
            "The aliases the file states for the RNA.",
            "The row states no alias.",
        ),
        meaning=Omitted,
    )
    accession: Field[str] = field(
        definition=_text(
            "The accession the file states for the RNA.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
    pubmed_id: Field[str] = field(
        definition=_text(
            "The publication the file cites.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
