"""Bind the cancer gene rows to the annotation record."""

from ekatlas import (
    STR,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    NullableType,
    Purpose,
    node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.source.cgc.genes import CgcGenes


genes = CgcGenes.row_source()


cgc_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=genes,
    bind=lambda row: NodeValues(
        build_key=value_expression("CGC:").append(
            row.gene_symbol.alter_rows().drop_null()
        ),
        properties=AnnotationNode(
            label=value_expression("cancer gene"),
            value=row.role_in_cancer,
            source=value_expression("Cancer Gene Census"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="cgc_gene_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cgc_rows relation fulfils the annotation use as one thing the "
                "census asserts about a gene: each row supplies one annotation, keyed by "
                "the gene, covering every gene the census lists.",
                limitations=(
                    Limitation(
                        "The role is the census's own word and is stated in no "
                        "vocabulary, so the annotation carries no term; a gene the "
                        "census states no role for carries an absent value."
                    ),
                ),
            ),
            claims=(Claim("One cancer gene row produces one annotation node."),),
        ),
    ),
)
