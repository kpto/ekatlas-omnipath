"""Each human gene and the regulatory elements the resource states near it."""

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
from project.relation.source.oreganno.rows import OregannoRows


# The resource states elements across species; the graph reads the human rows.
rows = OregannoRows.row_source().where(
    lambda row: row.species.default_to("").equals("Homo sapiens")
)


class OregannoKey(Shape):
    gene: Selection[str]
    element_type: Selection[str]
    pmid: Selection[str]


# A gene the resource states with surrounding text does not match the symbol
# shape, so its captured name is null and group_by drops the row.
elements = rows.group_by(
    keys=OregannoKey,
    by=lambda row: {
        "gene": regex_capture(
            row.gene_symbol.alter_rows().drop_null(),
            value_expression("^([A-Za-z][A-Za-z0-9_.-]*)$"),
        ),
        "element_type": row.type.default_to(""),
        "pmid": row.pmid.default_to(""),
    },
)

element_key = elements.shape.by


class OregannoAnnotations(DerivedRelation(elements)):
    options = DerivedRelationOptions(
        name="oreganno_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per human gene, element type and publication",
                identity=("gene", "element_type", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the regulatory elements the resource records for human genes, "
                    "one row per gene, type and publication, so a consumer can follow "
                    "which regulatory elements a resource records near a gene.",
                    limitations=(
                        Limitation(
                            "The graph reads a human gene stated as a symbol and leaves "
                            "the rows another species or a mixed-case name."
                        ),
                        Limitation(
                            "The element's coordinates and the build are left; the "
                            "element is keyed by its type and publication."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one human gene, element type and publication the "
                        "resource states."
                    ),
                ),
            ),
        ),
    )

    gene = computed_field(
        element_key.extract(lambda key: key.gene),
        definition=FieldDefinition("The gene's symbol."),
        meaning=Omitted,
    )
    element_type = computed_field(
        element_key.extract(lambda key: key.element_type),
        definition=FieldDefinition(
            "The element's type.",
            null_meaning="The row states no type.",
        ),
        meaning=Omitted,
    )
    pmid = computed_field(
        element_key.extract(lambda key: key.pmid),
        definition=FieldDefinition(
            "The publication the element is stated with.",
            null_meaning="The row cites no publication.",
        ),
        meaning=Omitted,
    )
