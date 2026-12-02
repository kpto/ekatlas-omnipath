"""The protein-pathway rows, as the database states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.reactome_members import ReactomeMembers


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ReactomeMemberRows(SourceRelation[ReactomeMembers]):
    options = SourceRelationOptions(
        name="reactome_member_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per protein, pathway and evidence class",
                identity=("uniprot", "pathway_id", "evidence"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein-pathway rows the database states, one row per "
                    "protein, pathway and evidence class, by the positions the file "
                    "states them.",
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

    uniprot: Field[str] = field(
        definition=_text("The protein's accession.", "The row states none."),
        meaning=Omitted,
    )
    pathway_id: Field[str] = field(
        definition=_text("The pathway's identifier.", "The row states none."),
        meaning=Omitted,
    )
    url: Field[str] = field(
        definition=_text("The pathway's browser address.", "The row states none."),
        meaning=Omitted,
    )
    pathway_name: Field[str] = field(
        definition=_text("The pathway's name.", "The row states none."),
        meaning=Omitted,
    )
    evidence: Field[str] = field(
        definition=_text(
            "The evidence class the row rests on.",
            "The row states no class.",
        ),
        meaning=Omitted,
    )
    species: Field[str] = field(
        definition=_text(
            "The organism the row is stated for, which the row predicate names.",
            "The row states no organism.",
        ),
        meaning=Omitted,
    )
