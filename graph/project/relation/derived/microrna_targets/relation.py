"""The microRNA-target interactions the graph's scope covers."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    any_of,
    computed_field,
)

from project.relation.source.mirdeathdb.targets import MirDeathDbTargets


rows = MirDeathDbTargets.row_source().where(
    lambda row: any_of(
        row.tax_id.default_to("").equals("9606"),
        row.tax_id.default_to("").equals("10090"),
        row.tax_id.default_to("").equals("10116"),
    )
)


class MicroRnaTargets(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="microrna_targets",
        contract=Contract(
            definition=Definition(
                grain="one row per microRNA, target gene and reference",
                identity=("mirna_symbol", "gene_symbol", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the microRNA-target interactions the graph's scope covers, so "
                    "a consumer can follow a microRNA to what it is reported to act on.",
                    limitations=(
                        Limitation(
                            "The rows are restricted to human, mouse and rat; a pair "
                            "the source states only in another organism is not read."
                        ),
                        Limitation(
                            "The effect is the source's own word for the pair and is "
                            "not mapped onto one vocabulary."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one microRNA, target gene and reference."),
                ),
            ),
        ),
    )

    mirna_symbol = computed_field(
        rows.shape.mirna_symbol,
        definition=FieldDefinition(
            "The microRNA's name as the source writes it.",
            null_meaning="The source states no microRNA.",
        ),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        rows.shape.gene_symbol,
        definition=FieldDefinition(
            "The target's gene symbol as the source writes it.",
            null_meaning="The source states no target.",
        ),
        meaning=Omitted,
    )
    action_mode = computed_field(
        rows.shape.action_mode,
        definition=FieldDefinition(
            "The effect the source reports for the pair.",
            null_meaning="The source reports no effect.",
        ),
        meaning=Omitted,
    )
    pmid = computed_field(
        rows.shape.pmid,
        definition=FieldDefinition(
            "The publication identifier the source records.",
            null_meaning="The source gives no reference.",
        ),
        meaning=Omitted,
    )
