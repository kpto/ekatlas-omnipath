"""Bind the missense-variant rows to the HAS_ANNOTATION edge."""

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
from project.relation.derived.humsavar_variants.relation import (
    HumsavarVariants,
)


variants = HumsavarVariants.row_source()


humsavar_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=variants,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.accession)
        .append("::HAS_ANNOTATION::HUMSAVAR:")
        .append(row.accession)
        .append("::")
        .append(row.ft_id)
        .append("::")
        .append(row.category),
        source_build_key=value_expression("UNIPROT:").append(
            row.accession
        ),
        target_build_key=value_expression("HUMSAVAR:")
        .append(row.accession)
        .append("::")
        .append(row.ft_id)
        .append("::")
        .append(row.category),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="humsavar_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The humsavar_variants relation fulfils the HAS_ANNOTATION use as the "
                "link from a protein to a variant the resource records on it: each row "
                "supplies one edge, keyed by the protein and the annotation, covering "
                "every variant the file states.",
                limitations=(
                    Limitation(
                        "A row whose accession or variant identifier is absent supplies "
                        "no edge; the edge carries no score."
                    ),
                ),
            ),
            claims=(Claim("One variant row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
