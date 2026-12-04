"""Bind the compound-group rows to the HAS_ANNOTATION edge."""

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
from project.relation.derived.macdb_groups.relation import MacdbGroups


rows = MacdbGroups.row_source()


macdb_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("PUBCHEM:")
        .append(row.pubchem_cid)
        .append("::HAS_ANNOTATION::MACDB:")
        .append(row.pubchem_cid)
        .append("::")
        .append(row.group),
        source_build_key=value_expression("PUBCHEM:").append(row.pubchem_cid),
        target_build_key=value_expression("MACDB:")
        .append(row.pubchem_cid)
        .append("::")
        .append(row.group),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="macdb_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The macdb_groups relation fulfils the HAS_ANNOTATION use as the link "
                "from a compound to the group the resource places it in: each row "
                "supplies one edge, keyed by the compound and the annotation.",
                limitations=(Limitation("The edge carries no score."),),
            ),
            claims=(Claim("One compound and group row produces one edge."),),
        ),
    ),
)
