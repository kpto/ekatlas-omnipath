"""The gene cross-reference rows, as the model states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.recon3d import Recon3d


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Recon3dGenes(SourceRelation[Recon3d]):
    options = SourceRelationOptions(
        name="recon3d_genes",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and identifier the model states",
                identity=("record", "system", "value"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene cross-references the model states, one row per gene "
                    "and identifier, with the system the identifier is stated in.",
                    limitations=(
                        Limitation(
                            "The model states many identifiers per gene; the graph "
                            "reads the systems the asset names."
                        ),
                    ),
                ),
            ),
        ),
    )

    record: Field[str] = field(
        definition=_text(
            "The model's own identifier for the gene.",
            "The record states no identifier.",
        ),
        meaning=Omitted,
    )
    system: Field[str] = field(
        definition=_text(
            "The system the cross-reference is stated in.",
            "The row states no system.",
        ),
        meaning=Omitted,
    )
    value: Field[str] = field(
        definition=_text(
            "The identifier the record states in that system.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
