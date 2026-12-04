"""Bind the compound-group rows to the annotation record."""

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
from project.relation.derived.macdb_groups.relation import MacdbGroups


rows = MacdbGroups.row_source()


macdb_group_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("MACDB:")
        .append(row.pubchem_cid)
        .append("::")
        .append(row.group),
        properties=AnnotationNode(
            label=value_expression("metabolite group"),
            value=row.group,
            source=value_expression("MACdb"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="macdb_group_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The macdb_groups relation fulfils the annotation use as one group the "
                "resource places a compound in: each row supplies one annotation, keyed "
                "by the compound and the group, carrying the group.",
                limitations=(
                    Limitation(
                        "The resource states the group as an identifier and no meaning "
                        "for it, so the annotation carries the identifier as stated."
                    ),
                ),
            ),
            claims=(Claim("One compound and group row produces one annotation node."),),
        ),
    ),
)
