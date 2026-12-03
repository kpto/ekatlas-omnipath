"""The enzyme-substrate relations, keyed by the two symbols and the residue."""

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
from project.relation.source.phosphatome.substrates import PhosphatomeSubstrateRows


rows = PhosphatomeSubstrateRows.row_source()


class PhosphatomeKey(Shape):
    left_gene: Selection[str]
    right_gene: Selection[str]
    residue: Selection[str]


# A partner the workbook states without a gene symbol does not match the symbol
# shape, so its captured name is null and group_by drops the row.
pairs = rows.group_by(
    keys=PhosphatomeKey,
    by=lambda row: {
        "left_gene": regex_capture(
            row.enzyme_gene_symbol.alter_rows().drop_null(),
            value_expression("^([A-Za-z][A-Za-z0-9_.-]*)$"),
        ),
        "right_gene": regex_capture(
            row.substrate_gene_symbol.alter_rows().drop_null(),
            value_expression("^([A-Za-z][A-Za-z0-9_.-]*)$"),
        ),
        "residue": row.substrate_residue_amino_acid_type_position.default_to(""),
    },
)

pair_key = pairs.shape.by


class PhosphatomeModifications(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="phosphatome_modifications",
        contract=Contract(
            definition=Definition(
                grain="one row per enzyme, substrate and stated residue",
                identity=("enzyme_key", "substrate_key", "residue"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the enzyme-substrate relations the resource curates, keyed by "
                    "the enzyme's symbol, the substrate's symbol and the residue, so a "
                    "consumer can follow which enzyme acts on which residue.",
                    limitations=(
                        Limitation(
                            "The resource curates kinases and phosphatases together; the "
                            "relation keys both as an enzyme acting on the substrate."
                        ),
                        Limitation(
                            "A partner the resource states without a gene symbol "
                            "contributes no row."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one enzyme, substrate and residue the resource "
                        "curates."
                    ),
                ),
            ),
        ),
    )

    enzyme_key = computed_field(
        value_expression("HGNC:").append(pair_key.extract(lambda key: key.left_gene)),
        definition=FieldDefinition("The enzyme's symbol with its system."),
        meaning=Omitted,
    )
    substrate_key = computed_field(
        value_expression("HGNC:").append(pair_key.extract(lambda key: key.right_gene)),
        definition=FieldDefinition("The substrate's symbol with its system."),
        meaning=Omitted,
    )
    residue = computed_field(
        pair_key.extract(lambda key: key.residue),
        definition=FieldDefinition(
            "The residue the resource states, as the amino acid and its position.",
            null_meaning="The resource states no residue.",
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("Phosphatome"),
        definition=FieldDefinition("The resource that states the relation."),
        meaning=Omitted,
    )
