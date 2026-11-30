"""The side-effect vocabulary, one row per term the rows state."""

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

from project.relation.source.sider.side_effects import SiderSideEffects


rows = SiderSideEffects.row_source()


class MeddraTermKey(Shape):
    term_id: Selection[str]
    term_name: Selection[str]


terms = rows.group_by(
    keys=MeddraTermKey,
    by=lambda row: {
        "term_id": row.meddra_id.alter_rows().drop_null(),
        "term_name": row.side_effect_name.alter_rows().drop_null(),
    },
)

term_key = terms.shape.by


class MeddraTerms(DerivedRelation(terms)):
    options = DerivedRelationOptions(
        name="meddra_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per vocabulary identifier and the name the rows state for it",
                identity=("term_id", "term_name"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the vocabulary terms the side-effect rows name, one row per "
                    "identifier, so a consumer can read what the identifier a record "
                    "carries actually means.",
                    limitations=(
                        Limitation(
                            "The names come from the side-effect rows, which state one "
                            "preferred name per identifier; the vocabulary file itself "
                            "states several preferred names for some identifiers, and "
                            "the graph does not yet choose between them."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one vocabulary identifier and the name the "
                        "side-effect rows state for it."
                    ),
                ),
            ),
        ),
    )

    term_id = computed_field(
        term_key.extract(lambda key: key.term_id),
        definition=FieldDefinition("The vocabulary identifier."),
        meaning=Omitted,
    )
    term_name = computed_field(
        term_key.extract(lambda key: key.term_name),
        definition=FieldDefinition("The term's name as the rows state it."),
        meaning=Omitted,
    )
