"""Each human gene and the long non-coding RNA associated with it."""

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
from project.relation.source.lncdisease.associations import LncdiseaseRows


# The resource records associations across organisms; the graph reads the human
# rows, because a gene symbol alone does not state its organism.
rows = LncdiseaseRows.row_source().where(
    lambda row: row.organism.default_to("").equals("Human")
)


class LncdiseaseKey(Shape):
    gene: Selection[str]
    lncrna: Selection[str]
    interaction_type: Selection[str]


# A gene the file states in mixed case is a protein name or another organism's
# symbol, so its captured name is null and group_by drops the row.
associations = rows.group_by(
    keys=LncdiseaseKey,
    by=lambda row: {
        "gene": regex_capture(
            row.gene.alter_rows().drop_null(),
            value_expression("^([A-Z][A-Z0-9-]*)$"),
        ),
        "lncrna": row.lncrna.default_to(""),
        "interaction_type": row.interaction_type.default_to(""),
    },
)

association_key = associations.shape.by


class LncdiseaseAnnotations(DerivedRelation(associations)):
    options = DerivedRelationOptions(
        name="lncdisease_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per human gene, RNA and kind the resource states",
                identity=("gene", "lncrna", "interaction_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the long non-coding RNAs the resource associates with human "
                    "genes, one row per association, so a consumer can follow which RNAs "
                    "a resource associates with a gene.",
                    limitations=(
                        Limitation(
                            "The graph reads a human gene stated as an upper-case symbol "
                            "and leaves the rows another organism or a mixed-case name."
                        ),
                        Limitation(
                            "The association's kind is the resource's own word and is "
                            "carried as stated."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one human gene, RNA and kind the resource states."
                    ),
                ),
            ),
        ),
    )

    gene = computed_field(
        association_key.extract(lambda key: key.gene),
        definition=FieldDefinition("The gene's symbol."),
        meaning=Omitted,
    )
    lncrna = computed_field(
        association_key.extract(lambda key: key.lncrna),
        definition=FieldDefinition(
            "The long non-coding RNA the resource names.",
            null_meaning="The row names no RNA.",
        ),
        meaning=Omitted,
    )
    interaction_type = computed_field(
        association_key.extract(lambda key: key.interaction_type),
        definition=FieldDefinition(
            "The kind of interaction the resource states.",
            null_meaning="The row states no kind.",
        ),
        meaning=Omitted,
    )
