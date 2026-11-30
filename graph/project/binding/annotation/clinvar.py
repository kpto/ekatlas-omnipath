"""Bind the gene and condition pairs to the annotation record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.derived.clinvar_gene_conditions.relation import (
    ClinVarGeneConditions,
)


pairs = ClinVarGeneConditions.row_source()


clinvar_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=pairs,
    bind=lambda row: NodeValues(
        build_key=value_expression("CLINVAR:")
        .append(row.gene_symbol)
        .append("::")
        .append(row.mondo_id),
        properties=AnnotationNode(
            label=value_expression("disease"),
            value=row.condition_name,
            source=value_expression("ClinVar"),
            term=row.mondo_id,
        ),
    ),
    name="clinvar_gene_condition_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The clinvar_gene_conditions relation fulfils the annotation use as one "
                "condition a gene's variants are classified against: each row supplies "
                "one annotation, keyed by the gene and the condition, covering every "
                "pair the archive states and the vocabulary defines.",
                limitations=(
                    Limitation(
                        "The annotation states the condition and the gene; the variant's "
                        "own classification is not carried."
                    ),
                ),
            ),
            claims=(Claim("One pair produces one annotation node."),),
        ),
    ),
)
