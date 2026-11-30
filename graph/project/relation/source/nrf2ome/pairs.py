"""The protein pair rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.nrf2ome import Nrf2ome


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Nrf2omePairs(SourceRelation[Nrf2ome]):
    options = SourceRelationOptions(
        name="protein_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per protein pair",
                identity=("protein_a", "protein_b", "pubmed_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein pairs the network states, one row per pair.",
                    limitations=(Limitation("A row states two flags the graph does not interpret."),),
                ),
            ),
        ),
    )

    # The file states no header, so the fields are fixed by position.
    protein_a: Field[str] = field(
        definition=_text("The first protein's accession.", "The row states none."), meaning=Omitted
    )
    protein_b: Field[str] = field(
        definition=_text("The second protein's accession.", "The row states none."), meaning=Omitted
    )
    first_flag: Field[str] = field(
        definition=_text("The first flag the row states.", "The row states none."), meaning=Omitted
    )
    second_flag: Field[str] = field(
        definition=_text("The second flag the row states.", "The row states none."), meaning=Omitted
    )
    sign: Field[str] = field(
        definition=_text("The sign the row states.", "The row states none."), meaning=Omitted
    )
    pubmed_id: Field[str] = field(
        definition=_text("The reference the row cites.", "The row cites none."), meaning=Omitted
    )
