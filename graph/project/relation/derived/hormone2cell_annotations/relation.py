"""Each gene the atlas classifies and the category it states, one row per gene."""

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
from project.relation.source.hormone2cell.genes import Hormone2cellRows


rows = Hormone2cellRows.row_source()


class Hormone2cellKey(Shape):
    gene: Selection[str]
    category: Selection[str]


# A gene the atlas states with surrounding text does not match the symbol shape,
# so its captured name is null and group_by drops the row.
genes = rows.group_by(
    keys=Hormone2cellKey,
    by=lambda row: {
        "gene": regex_capture(
            row.gene.alter_rows().drop_null(),
            value_expression("^([A-Za-z][A-Za-z0-9_.-]*)$"),
        ),
        "category": row.category.default_to(""),
    },
)

gene_key = genes.shape.by


class Hormone2cellAnnotations(DerivedRelation(genes)):
    options = DerivedRelationOptions(
        name="hormone2cell_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and category the atlas states",
                identity=("gene", "category"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the atlas gathers as endocrine, one row per gene with "
                    "its category, so a consumer can follow which genes an atlas places "
                    "among hormones and receptors.",
                    limitations=(
                        Limitation(
                            "The category is the atlas's own word and is carried as "
                            "stated."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one gene and category the atlas states."),
                ),
            ),
        ),
    )

    gene = computed_field(
        gene_key.extract(lambda key: key.gene),
        definition=FieldDefinition("The gene's symbol."),
        meaning=Omitted,
    )
    category = computed_field(
        gene_key.extract(lambda key: key.category),
        definition=FieldDefinition(
            "The category the atlas states.",
            null_meaning="The row states no category.",
        ),
        meaning=Omitted,
    )
