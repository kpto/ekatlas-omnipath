"""Each target gene and the ligand the guide associates with it, one row per pair."""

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
from project.relation.source.guidetopharma.interactions import (
    GuidetopharmaInteractionRows,
)


rows = GuidetopharmaInteractionRows.row_source()


class GuidetopharmaKey(Shape):
    target_gene: Selection[str]
    ligand: Selection[str]
    action: Selection[str]


# A target the guide states without a gene symbol does not match the symbol
# shape, so its captured name is null and group_by drops the row.
pairs = rows.group_by(
    keys=GuidetopharmaKey,
    by=lambda row: {
        "target_gene": regex_capture(
            row.target_gene_symbol.alter_rows().drop_null(),
            value_expression("^([A-Za-z][A-Za-z0-9_.-]*)$"),
        ),
        "ligand": row.ligand.default_to(""),
        "action": row.action.default_to(""),
    },
)

pair_key = pairs.shape.by


class GuidetopharmaAnnotations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="guidetopharma_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per target gene, ligand and action the guide states",
                identity=("target_gene", "ligand", "action"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligands and actions the guide associates with a target "
                    "gene, one row per pair, so a consumer can follow which ligands a "
                    "guide associates with a gene's product.",
                    limitations=(
                        Limitation(
                            "A ligand is often a small molecule; the graph carries its "
                            "name as stated and not as a molecule."
                        ),
                        Limitation(
                            "A target the guide states without a gene symbol contributes "
                            "no row."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one target gene, ligand and action the guide states."
                    ),
                ),
            ),
        ),
    )

    target_gene = computed_field(
        pair_key.extract(lambda key: key.target_gene),
        definition=FieldDefinition("The target's gene symbol."),
        meaning=Omitted,
    )
    ligand = computed_field(
        pair_key.extract(lambda key: key.ligand),
        definition=FieldDefinition(
            "The ligand's name as the guide writes it.",
            null_meaning="The row names no ligand.",
        ),
        meaning=Omitted,
    )
    action = computed_field(
        pair_key.extract(lambda key: key.action),
        definition=FieldDefinition(
            "The action the guide states.",
            null_meaning="The row states no action.",
        ),
        meaning=Omitted,
    )
