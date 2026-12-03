"""Each kinase and the classification the resource states for it."""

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
from project.relation.source.kinclass.rows import KinclassRows


rows = KinclassRows.row_source()


class KinclassKey(Shape):
    name: Selection[str]
    group: Selection[str]
    family: Selection[str]


# A name the file states with surrounding text does not match the symbol shape, so
# its captured name is null and group_by drops the row.
classes = rows.group_by(
    keys=KinclassKey,
    by=lambda row: {
        "name": regex_capture(
            row.name.alter_rows().drop_null(),
            value_expression("^([A-Za-z][A-Za-z0-9_.-]*)$"),
        ),
        "group": row.group.default_to(""),
        "family": row.family.default_to(""),
    },
)

class_key = classes.shape.by


class KinclassAnnotations(DerivedRelation(classes)):
    options = DerivedRelationOptions(
        name="kinclass_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per kinase and stated classification",
                identity=("name", "group", "family"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the kinase classification the resource states, one row per "
                    "kinase with its group and family, so a consumer can follow a kinase "
                    "to the family a resource places it in.",
                    limitations=(
                        Limitation(
                            "The classification is the resource's own groups and "
                            "families, carried as stated and not resolved onto a "
                            "vocabulary."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one kinase and classification the resource states."),
                ),
            ),
        ),
    )

    name = computed_field(
        class_key.extract(lambda key: key.name),
        definition=FieldDefinition("The kinase's symbol."),
        meaning=Omitted,
    )
    group = computed_field(
        class_key.extract(lambda key: key.group),
        definition=FieldDefinition(
            "The group the resource places the kinase in.",
            null_meaning="The row states no group.",
        ),
        meaning=Omitted,
    )
    family = computed_field(
        class_key.extract(lambda key: key.family),
        definition=FieldDefinition(
            "The family the resource places the kinase in.",
            null_meaning="The row states no family.",
        ),
        meaning=Omitted,
    )
