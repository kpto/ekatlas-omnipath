"""Bind the gene-to-phenotype rows to the annotation record."""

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
from project.relation.source.hpo_genes.annotations import HpoAnnotations


rows = HpoAnnotations.row_source()


hpo_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("HPO:")
        .append(row.ncbi_gene_id.alter_rows().drop_null())
        .append("::")
        .append(row.hpo_id.alter_rows().drop_null())
        .append("::")
        .append(row.disease_id.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("phenotype"),
            value=row.hpo_name,
            source=value_expression("HPO"),
            term=row.hpo_id,
        ),
    ),
    name="hpo_gene_phenotype_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The hpo_annotations relation fulfils the annotation use as one thing "
                "the consortium records about a gene: each row supplies one annotation, "
                "keyed by the gene, the phenotype and the disease context, covering "
                "every association the file states.",
                limitations=(
                    Limitation(
                        "The annotation states the phenotype and its identifier; the "
                        "frequency the row states is not carried."
                    ),
                ),
            ),
            claims=(Claim("One annotation row produces one annotation node."),),
        ),
    ),
)
