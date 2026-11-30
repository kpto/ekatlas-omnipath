"""The reported pairs with their event resolved onto a vocabulary term."""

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
    computed_field,
)

from project.relation.source.offsides.side_effects import OffsidesEffects
from project.relation.source.sider_meddra.terms import MeddraTerms


rows = OffsidesEffects.row_source()

joined = rows.join(
    MeddraTerms.row_source(),
    on=lambda effect, term: (effect.condition_meddra_id, term.numeric_code),
    how="inner",
)


class OffsidesPairs(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="offsides_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per reported drug and event pair whose event the vocabulary publishes",
                identity=("drug_id", "term_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the reported pairs with the event resolved onto the vocabulary "
                    "term the graph publishes, so the identifier a record carries can be "
                    "read and the vocabulary bridges the resource's numeric codes.",
                    limitations=(
                        Limitation(
                            "The resource states 14,585 event codes and the published "
                            "preferred-term vocabulary covers 13,509, so a pair whose "
                            "event is not published is absent."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one reported pair and the concept its event code "
                        "resolves to."
                    ),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        joined.shape.left.extract(lambda effect: effect.drug_rxnorn_id).alter_rows()
        .drop_null(),
        definition=FieldDefinition("The drug's identifier in the resource."),
        meaning=Omitted,
    )
    drug_name = computed_field(
        joined.shape.left.extract(lambda effect: effect.drug_concept_name),
        definition=FieldDefinition("The drug's name as the resource states it."),
        meaning=Omitted,
    )
    term_id = computed_field(
        joined.shape.right.extract(lambda term: term.concept_id).alter_rows().drop_null(),
        definition=FieldDefinition("The vocabulary concept the event resolves to."),
        meaning=Omitted,
    )
    event_name = computed_field(
        joined.shape.left.extract(lambda effect: effect.condition_concept_name),
        definition=FieldDefinition("The event's name as the resource states it."),
        meaning=Omitted,
    )
