"""The pathway membership rows, as the file states them."""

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

from project.asset.netpath import Netpath


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class NetpathMembership(SourceRelation[Netpath]):
    options = SourceRelationOptions(
        name="membership",
        contract=Contract(
            definition=Definition(
                grain="one row per pathway and molecule the source states",
                identity=("uniprot", "pathway"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pathways the resource states and the molecules it places "
                    "in each one, one row per pathway and molecule.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own placement; it states no "
                            "reaction, no direction and no role inside the pathway."
                        ),
                    ),
                ),
            ),
        ),
    )

    uniprot: Field[str] = field(
        definition=_text(
            "The molecule's accession as the source writes it.",
            "The source states no accession.",
        ),
        meaning=Omitted,
    )
    genesymbol: Field[str] = field(
        definition=_text(
            "The molecule's gene symbol as the source writes it.",
            "The source states no symbol.",
        ),
        meaning=Omitted,
    )
    pathway: Field[str] = field(
        definition=_text(
            "The pathway's name as the source writes it.",
            "The source states no pathway.",
        ),
        meaning=Omitted,
    )
