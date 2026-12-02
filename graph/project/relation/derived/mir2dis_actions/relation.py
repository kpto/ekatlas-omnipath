"""The microRNA-target pairs the disease resource curates."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, computed_field,
)

from project.relation.source.mir2dis.targets import Mir2DisTargets


rows = Mir2DisTargets.row_source()


class Mir2DisActions(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="mir2dis_actions",
        contract=Contract(
            definition=Definition(
                grain="one row per microRNA, target and reference",
                identity=("mirna_symbol", "gene_symbol", "reference"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the microRNA-target pairs the disease resource curated, one "
                    "row per pair and reference, so a consumer can follow a microRNA to "
                    "a target it is reported to act on.",
                    limitations=(
                        Limitation(
                            "The resource states no effect, so the row carries the pair "
                            "and the reference only."
                        ),
                    ),
                ),
                claims=(Claim("One row is one microRNA, target and reference."),),
            ),
        ),
    )

    mirna_symbol = computed_field(
        rows.shape.mirna,
        definition=FieldDefinition(
            "The microRNA's name as the resource writes it.",
            null_meaning="The resource states no microRNA.",
        ),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        rows.shape.validated_target,
        definition=FieldDefinition(
            "The target's symbol as the resource writes it.",
            null_meaning="The resource states no target.",
        ),
        meaning=Omitted,
    )
    reference = computed_field(
        rows.shape.reference,
        definition=FieldDefinition(
            "The reference title the resource states.",
            null_meaning="The resource gives no reference.",
        ),
        meaning=Omitted,
    )
