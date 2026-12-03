"""The cancer-associated molecules, one row per gene and class."""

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

from project.relation.source.zhong2015.records import Zhong2015Rows


rows = Zhong2015Rows.row_source()


class Zhong2015Key(Shape):
    symbol: Selection[str]
    cam_type: Selection[str]


# A row with no symbol cannot name a molecule, so the key takes the bare symbol
# and group_by drops the row.
classes = rows.group_by(
    keys=Zhong2015Key,
    by=lambda row: {
        "symbol": row.symbol.alter_rows().drop_null(),
        "cam_type": row.cam_type.default_to(""),
    },
)

class_key = classes.shape.by


class Zhong2015Annotations(DerivedRelation(classes)):
    options = DerivedRelationOptions(
        name="zhong2015_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and class the census states",
                identity=("symbol", "cam_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the census classifies as cancer-associated, one row "
                    "per gene and class, so a consumer can follow which genes a census "
                    "places among cancer molecules.",
                    limitations=(
                        Limitation(
                            "The class is the census's own short code and is carried as "
                            "stated, not resolved onto a vocabulary."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one gene and class the census states."),
                ),
            ),
        ),
    )

    symbol = computed_field(
        class_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The gene's symbol as the census writes it."),
        meaning=Omitted,
    )
    cam_type = computed_field(
        class_key.extract(lambda key: key.cam_type),
        definition=FieldDefinition(
            "The class code the census states for the gene.",
            null_meaning="The row states no class.",
        ),
        meaning=Omitted,
    )
