"""The interactions with both references resolved onto gene names."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, computed_field,
    value_expression,
)

from project.relation.derived.spike_left.relation import SpikeLeftMapped
from project.relation.source.spike.genes import SpikeGeneRows


partial = SpikeLeftMapped.row_source()

joined = partial.join(
    SpikeGeneRows.row_source(),
    on=lambda side, gene: (side.protein_b, gene.id),
    how="inner",
)


class SpikePairs(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="spike_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction whose two references resolve to genes",
                identity=("spike_accession",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interactions with both references resolved onto gene names, "
                    "so the interaction layer can count the resource in the symbol space.",
                    limitations=(
                        Limitation(
                            "An interaction whose second reference does not resolve is "
                            "absent rather than guessed."
                        ),
                    ),
                ),
                claims=(Claim("One row is one interaction and the two gene names."),),
            ),
        ),
    )

    spike_accession = computed_field(
        joined.shape.left.extract(lambda side: side.spike_accession),
        definition=FieldDefinition("The database's own accession."),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(
            joined.shape.left.extract(lambda side: side.left_symbol)
        ),
        definition=FieldDefinition("The first gene's key with its system."),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(
            joined.shape.right.extract(lambda gene: gene.name).alter_rows().drop_null()
        ),
        definition=FieldDefinition("The second gene's key with its system."),
        meaning=Omitted,
    )
