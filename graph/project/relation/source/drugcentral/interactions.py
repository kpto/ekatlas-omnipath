"""The drug-target rows, as the file states them."""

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

from project.asset.drugcentral import DrugCentral


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class DrugCentralInteractions(SourceRelation[DrugCentral]):
    options = SourceRelationOptions(
        name="drug_targets",
        contract=Contract(
            definition=Definition(
                grain="one row per drug, target and measured activity",
                identity=("struct_id", "accession", "act_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the drug-target interactions the resource records, one row "
                    "per drug, target and measured activity.",
                    limitations=(
                        Limitation(
                            "A row states one assay's activity; the resource states "
                            "neither a direction nor a therapeutic indication."
                        ),
                    ),
                ),
            ),
        ),
    )

    struct_id: Field[str] = field(
        definition=_text(
            "The resource's own identifier for the drug structure.",
            "The resource states no drug identifier.",
        ),
        meaning=Omitted,
    )
    accession: Field[str] = field(
        definition=_text(
            "The target's accession as the resource writes it.",
            "The resource states no target accession.",
        ),
        meaning=Omitted,
    )
    gene: Field[str] = field(
        definition=_text(
            "The target's gene symbol as the resource writes it.",
            "The resource states no symbol.",
        ),
        meaning=Omitted,
    )
    action_type: Field[str] = field(
        definition=_text(
            "The action the resource states for the drug on the target.",
            "The resource states no action.",
        ),
        meaning=Omitted,
    )
    act_value: Field[float] = field(
        definition=FieldDefinition(
            "The activity value the resource measured.",
            null_meaning="The resource records no value.",
        ),
        meaning=Omitted,
    )
    act_type: Field[str] = field(
        definition=_text(
            "The kind of activity the resource measured, such as an inhibitory "
            "concentration.",
            "The resource states no kind.",
        ),
        meaning=Omitted,
    )
