"""Bind the function annotations to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT, BindingOptions, Claim, EdgeValues, Limitation, Meaning, NullableType,
    Purpose, edge_binding, value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.derived.goa_pairs.relation import GoaPairs


pairs = GoaPairs.row_source()


goa_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=pairs,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.accession)
        .append("::HAS_ANNOTATION::GOA:")
        .append(row.accession)
        .append("::")
        .append(row.go_id),
        source_build_key=value_expression("UNIPROT:").append(row.accession),
        target_build_key=value_expression("GOA:")
        .append(row.accession)
        .append("::")
        .append(row.go_id),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="goa_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The goa_pairs relation fulfils the HAS_ANNOTATION use as the link from "
                "a protein to a term the consortium associates with it: each row "
                "supplies one edge, keyed by the protein and the term.",
                limitations=(
                    Limitation(
                        "The edge states the consortium's association, not a measurement "
                        "and not a condition."
                    ),
                ),
            ),
            claims=(Claim("One annotation row produces one edge."),),
        ),
    ),
)
