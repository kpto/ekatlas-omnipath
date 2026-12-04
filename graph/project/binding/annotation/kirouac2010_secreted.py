"""Bind the secreted-ligand rows to the annotation record."""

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
from project.relation.source.kirouac2010_secreted.rows import KirouacSecreted


rows = KirouacSecreted.row_source()


kirouac_secreted_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("KIROUAC2010_SECRETED:").append(
            row.gene.alter_rows().drop_null()
        ),
        properties=AnnotationNode(
            label=value_expression("secreted ligand screen"),
            value=row.differential_expression.default_to("")
            .append(" (")
            .append(row.network.default_to(""))
            .append(")"),
            source=value_expression("Kirouac 2010"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="kirouac_secreted_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The kirouac_secreted relation fulfils the annotation use as one gene a "
                "secreted-ligand screen reports: each row supplies one annotation, keyed "
                "by the gene, carrying the condition and the assay.",
                limitations=(
                    Limitation(
                        "The annotation carries the study's own condition and assay; the "
                        "assay's detail is not carried."
                    ),
                ),
            ),
            claims=(Claim("One gene row produces one annotation node."),),
        ),
    ),
)
