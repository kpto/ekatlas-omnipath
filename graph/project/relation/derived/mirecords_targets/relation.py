"""The validated microRNA-target pairs, in the graph's scope."""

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

from project.relation.source.mirecords.interactions import MirecordsRows


rows = MirecordsRows.row_source().where(
    lambda row: any_of(
        row.target_gene_species_scientific.default_to("").equals("Homo sapiens"),
        row.target_gene_species_scientific.default_to("").equals("Mus musculus"),
        row.target_gene_species_scientific.default_to("")
        .equals("Rattus norvegicus"),
    )
)


class MirecordsTargets(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="mirecords_targets",
        contract=Contract(
            definition=Definition(
                grain="one row per microRNA, target gene and reference",
                identity=("mirna_symbol", "gene_symbol", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the validated microRNA-target pairs the resource states, one "
                    "row per pair and reference, so a consumer can follow a microRNA to "
                    "what it is reported to act on.",
                    limitations=(
                        Limitation(
                            "The rows are restricted to human, mouse and rat; a pair "
                            "the resource states only in another organism is not read."
                        ),
                        Limitation(
                            "The effect is the resource's own word for the pair and is "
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
        rows.shape.mirna_mature_id,
        definition=FieldDefinition(
            "The microRNA's name as the resource writes it.",
            null_meaning="The row states no microRNA.",
        ),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        rows.shape.target_gene_name,
        definition=FieldDefinition(
            "The target's gene symbol as the resource writes it.",
            null_meaning="The row states no target.",
        ),
        meaning=Omitted,
    )
    action_mode = computed_field(
        rows.shape.mirna_regulation,
        definition=FieldDefinition(
            "The effect the resource reports for the pair.",
            null_meaning="The resource reports no effect.",
        ),
        meaning=Omitted,
    )
    pmid = computed_field(
        rows.shape.pubmed_id,
        definition=FieldDefinition(
            "The publication identifier the resource records.",
            null_meaning="The resource gives no reference.",
        ),
        meaning=Omitted,
    )
