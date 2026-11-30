"""The gene rows, as the XML states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.spike import Spike


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class SpikeGeneRows(SourceRelation[Spike]):
    options = SourceRelationOptions(
        name="spike_genes",
        contract=Contract(
            definition=Definition(grain="one row per gene", identity=("spikeAccession",)),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene entries the database defines, one row per gene.",
                    limitations=(Limitation("A gene's aliases and cross-references are not read."),),
                ),
            ),
        ),
    )

    spike_accession: Field[str] = field(
        name="spikeAccession",
        definition=_text("The database's own accession.", "The element states none."),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=_text("The gene's name as the database writes it.", "The element states none."),
        meaning=Omitted,
    )
    id: Field[str] = field(
        definition=_text("The gene's identifier.", "The element states none."),
        meaning=Omitted,
    )
