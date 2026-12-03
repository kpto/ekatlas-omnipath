"""Each gene the census assesses and its DNA-binding domain, one row per gene."""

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
from project.relation.source.lambert2018.tfs import LambertTfRows


rows = LambertTfRows.row_source()


class LambertKey(Shape):
    name: Selection[str]
    dbd: Selection[str]


# A name the census states with surrounding text does not match the symbol shape,
# so its captured name is null and group_by drops the row.
genes = rows.group_by(
    keys=LambertKey,
    by=lambda row: {
        "name": regex_capture(
            row.name.alter_rows().drop_null(),
            value_expression("^([A-Za-z][A-Za-z0-9_.-]*)$"),
        ),
        "dbd": row.dbd.default_to(""),
    },
)

gene_key = genes.shape.by


class LambertTfAnnotations(DerivedRelation(genes)):
    options = DerivedRelationOptions(
        name="lambert_tf_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and DNA-binding domain the census states",
                identity=("name", "dbd"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the census assesses as transcription factors, one "
                    "row per gene with its DNA-binding domain, so a consumer can follow "
                    "which genes a census places among transcription factors.",
                    limitations=(
                        Limitation(
                            "The DNA-binding domain is the census's own class and is "
                            "carried as stated."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene and DNA-binding domain the census states."
                    ),
                ),
            ),
        ),
    )

    name = computed_field(
        gene_key.extract(lambda key: key.name),
        definition=FieldDefinition("The gene's symbol."),
        meaning=Omitted,
    )
    dbd = computed_field(
        gene_key.extract(lambda key: key.dbd),
        definition=FieldDefinition(
            "The DNA-binding domain the census states.",
            null_meaning="The row states no domain.",
        ),
        meaning=Omitted,
    )
