"""Bind the gene and condition pairs to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT,
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    NullableType,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.derived.clinvar_gene_conditions.relation import (
    ClinVarGeneConditions,
)


pairs = ClinVarGeneConditions.row_source()


clinvar_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=pairs,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.gene_symbol)
        .append("::HAS_ANNOTATION::CLINVAR:")
        .append(row.gene_symbol)
        .append("::")
        .append(row.mondo_id),
        source_build_key=value_expression("HGNC:").append(row.gene_symbol),
        target_build_key=value_expression("CLINVAR:")
        .append(row.gene_symbol)
        .append("::")
        .append(row.mondo_id),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="clinvar_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The clinvar_gene_conditions relation fulfils the HAS_ANNOTATION use as "
                "the link from a gene to a condition its variants are classified "
                "against: each row supplies one edge, keyed by the gene and the "
                "condition.",
                limitations=(
                    Limitation(
                        "The edge states the archive's classification of the gene's "
                        "variants, not a diagnosis or a patient."
                    ),
                ),
            ),
            claims=(Claim("One pair produces one edge."),),
        ),
    ),
)
