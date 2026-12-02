"""The binary interaction pairs the pathway export states, one row each."""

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
    Selection,
    Shape,
    computed_field,
)

from project.relation.derived.netpath_interactions._stage import NetPathSecondRows


rows = NetPathSecondRows.row_source()


class NetPathPairKey(Shape):
    symbol_a: Selection[str]
    symbol_b: Selection[str]
    interaction_type: Selection[str]
    interaction_type_id: Selection[str]
    pmid: Selection[str]


# The same pair may be stated in more than one entry with the same reference;
# the graph keeps one row per pair, type and reference.
pairs = rows.group_by(
    keys=NetPathPairKey,
    by=lambda row: {
        "symbol_a": row.symbol_a,
        "symbol_b": row.symbol_b,
        "interaction_type": row.interaction_type,
        "interaction_type_id": row.interaction_type_id,
        "pmid": row.pmid,
    },
)

pair_key = pairs.shape.by


class NetPathInteractions(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="netpath_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per pair of symbols, interaction type and reference",
                identity=("symbol_a", "symbol_b", "interaction_type_id", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pairs the export states as physically interacting, keyed "
                    "by the symbols their interactors carry, so a consumer can follow "
                    "what a molecule binds.",
                    limitations=(
                        Limitation(
                            "An interaction that lists a number of participants other "
                            "than two is not read, because it states a group and not a "
                            "pair."
                        ),
                        Limitation(
                            "The symbols are keyed in the human gene system whatever "
                            "organism the export states, so a symbol stated for another "
                            "organism is read as its human key."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one binary interaction the export states, with the "
                        "type and the reference it gives."
                    ),
                ),
            ),
        ),
    )

    symbol_a = computed_field(
        pair_key.extract(lambda key: key.symbol_a),
        definition=FieldDefinition("The first participant's symbol with its system."),
        meaning=Omitted,
    )
    symbol_b = computed_field(
        pair_key.extract(lambda key: key.symbol_b),
        definition=FieldDefinition("The second participant's symbol with its system."),
        meaning=Omitted,
    )
    interaction_type = computed_field(
        pair_key.extract(lambda key: key.interaction_type),
        definition=FieldDefinition(
            "The interaction type as the export writes it.",
            null_meaning="The export states no type.",
        ),
        meaning=Omitted,
    )
    interaction_type_id = computed_field(
        pair_key.extract(lambda key: key.interaction_type_id),
        definition=FieldDefinition(
            "The vocabulary identifier of the interaction type.",
            null_meaning="The export states no type identifier.",
        ),
        meaning=Omitted,
    )
    pmid = computed_field(
        pair_key.extract(lambda key: key.pmid),
        definition=FieldDefinition("The publication identifier the export records."),
        meaning=Omitted,
    )
