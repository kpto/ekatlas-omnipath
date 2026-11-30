"""The interactions with the first reference resolved onto its gene."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, computed_field,
)

from project.relation.source.spike.genes import SpikeGeneRows
from project.relation.source.spike_interactions.interactions import (
    SpikeInteractionRows,
)


interactions = SpikeInteractionRows.row_source()

joined = interactions.join(
    SpikeGeneRows.row_source(),
    on=lambda interaction, gene: (interaction.protein_a, gene.id),
    how="inner",
)


class SpikeLeftMapped(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="spike_left_mapped",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction whose first reference resolves to a gene",
                identity=("spike_accession", "protein_b", "left_symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interactions with the first reference resolved onto its "
                    "gene's name, so the second side can be resolved the same way.",
                    limitations=(
                        Limitation(
                            "An interaction whose first reference the gene entries do not "
                            "define is absent here."
                        ),
                    ),
                ),
                claims=(Claim("One row is one interaction and the first gene's name."),),
            ),
        ),
    )

    spike_accession = computed_field(
        joined.shape.left.extract(lambda interaction: interaction.spike_accession)
        .alter_rows()
        .drop_null(),
        definition=FieldDefinition("The database's own accession."),
        meaning=Omitted,
    )
    protein_b = computed_field(
        joined.shape.left.extract(lambda interaction: interaction.protein_b)
        .alter_rows()
        .drop_null(),
        definition=FieldDefinition("The second gene reference as stated."),
        meaning=Omitted,
    )
    left_symbol = computed_field(
        joined.shape.right.extract(lambda gene: gene.name).alter_rows().drop_null(),
        definition=FieldDefinition("The first gene's name."),
        meaning=Omitted,
    )
