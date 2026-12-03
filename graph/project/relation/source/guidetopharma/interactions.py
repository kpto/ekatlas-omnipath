"""The interaction rows, as the guide states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.guidetopharma import Guidetopharma


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class GuidetopharmaInteractionRows(SourceRelation[Guidetopharma]):
    options = SourceRelationOptions(
        name="guidetopharma_interaction_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per associated ligand and target the file states",
                identity=("target_id", "ligand_id", "action"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-target interactions the file states, one row per "
                    "pair with the target's identifier, gene symbol and accession, the "
                    "ligand and the action.",
                    limitations=(
                        Limitation(
                            "The guide states a ligand by its own identifier and name, "
                            "which the graph carries as written."
                        ),
                    ),
                ),
            ),
        ),
    )

    target_id: Field[str] = field(
        definition=_text(
            "The target's identifier in the guide.",
            "The row states no target identifier.",
        ),
        meaning=Omitted,
    )
    target_gene_symbol: Field[str] = field(
        definition=_text(
            "The target's gene symbol.",
            "The row states no target symbol.",
        ),
        meaning=Omitted,
    )
    target_uniprot_id: Field[str] = field(
        definition=_text(
            "The target's accession.",
            "The row states no target accession.",
        ),
        meaning=Omitted,
    )
    ligand_id: Field[str] = field(
        definition=_text(
            "The ligand's identifier in the guide.",
            "The row states no ligand identifier.",
        ),
        meaning=Omitted,
    )
    ligand: Field[str] = field(
        definition=_text(
            "The ligand's name.",
            "The row names no ligand.",
        ),
        meaning=Omitted,
    )
    action: Field[str] = field(
        definition=_text(
            "The action the guide states for the pair.",
            "The row states no action.",
        ),
        meaning=Omitted,
    )
    affinity_median: Field[str] = field(
        definition=_text(
            "The median affinity the guide states.",
            "The row states no affinity.",
        ),
        meaning=Omitted,
    )
