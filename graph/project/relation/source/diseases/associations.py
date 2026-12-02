"""The gene-disease rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.diseases import Diseases


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class DiseasesRows(SourceRelation[Diseases]):
    options = SourceRelationOptions(
        name="diseases_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per gene, disease, evidence source and type",
                identity=("protein_id", "disease_id", "evidence_source", "evidence_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene-disease associations the resource integrates, one row "
                    "per gene, disease and evidence, by the positions the file states.",
                    limitations=(
                        Limitation(
                            "The file states no header, so the fields are fixed by "
                            "position."
                        ),
                    ),
                ),
            ),
        ),
    )

    protein_id: Field[str] = field(
        definition=_text("The protein's identifier.", "The row states none."),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        definition=_text("The gene's symbol.", "The row states none."),
        meaning=Omitted,
    )
    disease_id: Field[str] = field(
        definition=_text("The disease's identifier.", "The row states none."),
        meaning=Omitted,
    )
    disease_name: Field[str] = field(
        definition=_text("The disease's name.", "The row states none."),
        meaning=Omitted,
    )
    evidence_source: Field[str] = field(
        definition=_text(
            "The database the evidence comes from.",
            "The row names no source.",
        ),
        meaning=Omitted,
    )
    evidence_type: Field[str] = field(
        definition=_text(
            "The kind of evidence the row rests on.",
            "The row states no kind.",
        ),
        meaning=Omitted,
    )
    score: Field[str] = field(
        definition=_text(
            "The score the resource assigns.",
            "The row states no score.",
        ),
        meaning=Omitted,
    )
