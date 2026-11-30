"""Bind the protein-family pairs to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT, BindingOptions, Claim, EdgeValues, Limitation, Meaning, NullableType,
    Purpose, edge_binding, value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.derived.interpro_pairs.relation import InterproPairs


pairs = InterproPairs.row_source()


interpro_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=pairs,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.accession)
        .append("::HAS_ANNOTATION::INTERPRO:")
        .append(row.accession)
        .append("::")
        .append(row.term_id),
        source_build_key=value_expression("UNIPROT:").append(row.accession),
        target_build_key=value_expression("INTERPRO:")
        .append(row.accession)
        .append("::")
        .append(row.term_id),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="interpro_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The interpro_pairs relation fulfils the HAS_ANNOTATION use as the link "
                "from a protein to a family its region belongs to.",
                limitations=(Limitation("The edge states the family, not where it sits."),),
            ),
            claims=(Claim("One pair produces one edge."),),
        ),
    ),
)
