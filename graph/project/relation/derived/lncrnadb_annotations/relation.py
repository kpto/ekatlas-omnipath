"""Each human long non-coding RNA and the component the database associates."""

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
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.relation.source.lncrnadb.associations import LncrnadbAssociations


# The database records associations across organisms; the graph reads the human
# rows, because a symbol alone does not state its organism. An entry that states
# no component states no association, so it supplies no row.
rows = LncrnadbAssociations.row_source().where(
    lambda row: row.species.default_to("")
    .equals("Homo sapiens (Human)")
    .and_(row.component.default_to("").equals("").not_())
)


class LncrnadbKey(Shape):
    lncrna: Selection[str]
    component: Selection[str]
    component_type: Selection[str]
    pubmed: Selection[str]


# An RNA the database states in mixed case is not a symbol, so its captured name
# is null and group_by drops the row.
associations = rows.group_by(
    keys=LncrnadbKey,
    by=lambda row: {
        "lncrna": regex_capture(
            row.lncrna.alter_rows().drop_null(),
            value_expression("^([A-Z][A-Z0-9-]*)$"),
        ),
        "component": row.component.default_to(""),
        "component_type": row.component_type.default_to(""),
        "pubmed": row.pubmed.default_to(""),
    },
)

association_key = associations.shape.by


class LncrnadbAnnotations(DerivedRelation(associations)):
    options = DerivedRelationOptions(
        name="lncrnadb_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per human RNA and component the database states",
                identity=("lncrna", "component", "component_type", "pubmed"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the components the database associates with human long "
                    "non-coding RNAs, one row per RNA and component, so a consumer can "
                    "follow what a database associates with an RNA.",
                    limitations=(
                        Limitation(
                            "The graph reads a human RNA stated as an upper-case symbol "
                            "and leaves the rows another organism or a mixed-case name."
                        ),
                        Limitation(
                            "The component is the name the database writes and is "
                            "carried as stated, not resolved onto a molecule."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one human RNA and the component the database "
                        "associates with it."
                    ),
                ),
            ),
        ),
    )

    lncrna = computed_field(
        association_key.extract(lambda key: key.lncrna),
        definition=FieldDefinition(
            "The long non-coding RNA's symbol.",
            null_meaning="The row names no RNA symbol.",
        ),
        meaning=Omitted,
    )
    component = computed_field(
        association_key.extract(lambda key: key.component),
        definition=FieldDefinition(
            "The name of the component the database associates.",
            null_meaning="The row names no component.",
        ),
        meaning=Omitted,
    )
    component_type = computed_field(
        association_key.extract(lambda key: key.component_type),
        definition=FieldDefinition(
            "The kind of the component the database states.",
            null_meaning="The row states no component kind.",
        ),
        meaning=Omitted,
    )
    pubmed = computed_field(
        association_key.extract(lambda key: key.pubmed),
        definition=FieldDefinition(
            "The publication the database cites.",
            null_meaning="The row cites no publication.",
        ),
        meaning=Omitted,
    )
