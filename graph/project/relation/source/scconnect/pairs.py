"""The signalling pair rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.scconnect import Scconnect


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ScconnectPairs(SourceRelation[Scconnect]):
    options = SourceRelationOptions(
        name="signalling_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand and target gene",
                identity=("interaction_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene-gene pairs the resource states, one row per pair.",
                    limitations=(Limitation("A row is the resource's own curation."),),
                ),
            ),
        ),
    )

    interaction_id: Field[str] = field(
        definition=_text("The resource's identifier.", "The row states no identifier."), meaning=Omitted
    )
    ligand_gene_symbol: Field[str] = field(
        definition=_text("The ligand's gene symbol.", "The row states no ligand."), meaning=Omitted
    )
    target_gene_symbol: Field[str] = field(
        definition=_text("The target's gene symbol.", "The row states no target."), meaning=Omitted
    )
    ligand_species: Field[str] = field(
        definition=_text("The ligand's species.", "The row states none."), meaning=Omitted
    )
    target_species: Field[str] = field(
        definition=_text("The target's species.", "The row states none."), meaning=Omitted
    )
