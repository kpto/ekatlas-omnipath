"""The interaction rows, as the XML states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.spike_interactions import SpikeInteractions


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class SpikeInteractionRows(SourceRelation[SpikeInteractions]):
    options = SourceRelationOptions(
        name="spike_interactions",
        contract=Contract(
            definition=Definition(grain="one row per interaction", identity=("spikeAccession",)),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interactions the database states, one row per interaction.",
                    limitations=(Limitation("A row states no direction."),),
                ),
            ),
        ),
    )

    spike_accession: Field[str] = field(
        name="spikeAccession",
        definition=_text("The database's own accession.", "The element states none."),
        meaning=Omitted,
    )
    id: Field[str] = field(
        definition=_text("The database's identifier.", "The element states none."),
        meaning=Omitted,
    )
    protein_a: Field[str] = field(
        name="ProteinA",
        definition=_text("The first gene reference.", "The element states none."),
        meaning=Omitted,
    )
    protein_b: Field[str] = field(
        name="ProteinB",
        definition=_text("The second gene reference.", "The element states none."),
        meaning=Omitted,
    )
