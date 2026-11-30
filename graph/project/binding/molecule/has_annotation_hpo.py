"""Bind the gene-to-phenotype rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.hpo_genes.annotations import HpoAnnotations


rows = HpoAnnotations.row_source()


hpo_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("ENTREZ:")
        .append(row.ncbi_gene_id.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::HPO:")
        .append(row.ncbi_gene_id.alter_rows().drop_null())
        .append("::")
        .append(row.hpo_id.alter_rows().drop_null())
        .append("::")
        .append(row.disease_id.alter_rows().drop_null()),
        source_build_key=value_expression("ENTREZ:").append(
            row.ncbi_gene_id.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HPO:")
        .append(row.ncbi_gene_id.alter_rows().drop_null())
        .append("::")
        .append(row.hpo_id.alter_rows().drop_null())
        .append("::")
        .append(row.disease_id.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="hpo_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The hpo_annotations relation fulfils the HAS_ANNOTATION use as the "
                "link from a gene to a phenotype recorded for it: each row supplies one "
                "edge, keyed by the gene, the phenotype and the disease context, "
                "covering every association the file states.",
                limitations=(
                    Limitation(
                        "The edge states that the consortium records the phenotype for "
                        "the gene; it carries no frequency and no patient."
                    ),
                ),
            ),
            claims=(Claim("One annotation row produces one edge."),),
        ),
    ),
)
