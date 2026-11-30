"""The accession and Ensembl protein rows, as the authority states them."""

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

from project.asset.uniprot_protein_ids import UniprotProteinIds


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ProteinIdRows(SourceRelation[UniprotProteinIds]):
    options = SourceRelationOptions(
        name="protein_ids",
        contract=Contract(
            definition=Definition(
                grain="one row per accession and Ensembl protein identifier",
                identity=("accession", "ensp"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the Ensembl protein identifiers the authority maps to human protein accessions.",
                    limitations=(
                        Limitation(
                            "A row is a cross-reference the authority publishes, not an "
                            "observation."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the fields are fixed by position.
    accession: Field[str] = field(
        definition=_text(
            "The protein accession the row is about.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
    id_type: Field[str] = field(
        definition=_text(
            "The identifier system the row states.",
            "The row states no identifier system.",
        ),
        meaning=Omitted,
    )
    ensp: Field[str] = field(
        definition=_text(
            "The Ensembl protein identifier the row states.",
            "The row states no Ensembl protein identifier.",
        ),
        meaning=Omitted,
    )
