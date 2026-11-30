"""The role flag rows, as the file states them."""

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

from project.asset.cellphonedb import CellPhoneDb


def _flag(value: str, role: str) -> FieldDefinition:
    return FieldDefinition(
        f"Whether the source flags the molecule for the {role} role.",
        null_meaning="The source states no flag.",
    )


class CellPhoneDbProteins(SourceRelation[CellPhoneDb]):
    options = SourceRelationOptions(
        name="proteins",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule the source annotates",
                identity=("uniprot",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the role flags the resource records for each molecule, one "
                    "row per molecule.",
                    limitations=(
                        Limitation(
                            "A row states the resource's own flags; it does not state "
                            "why a molecule carries a role or where the evidence is."
                        ),
                    ),
                ),
            ),
        ),
    )

    uniprot: Field[str] = field(
        definition=FieldDefinition(
            "The molecule's accession as the source writes it.",
            null_meaning="The source states no accession.",
        ),
        meaning=Omitted,
    )
    transmembrane: Field[str] = field(
        definition=_flag("transmembrane", "transmembrane"),
        meaning=Omitted,
    )
    secreted: Field[str] = field(
        definition=_flag("secreted", "secreted"),
        meaning=Omitted,
    )
    receptor: Field[str] = field(
        definition=_flag("receptor", "receptor"),
        meaning=Omitted,
    )
