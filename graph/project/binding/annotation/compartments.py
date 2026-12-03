"""Bind the resource's localization rows to the annotation record."""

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
from project.relation.source.compartments.human import CompartmentsHumanRows


rows = CompartmentsHumanRows.row_source()


compartments_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("COMPARTMENTS:")
        .append(row.symbol.alter_rows().drop_null())
        .append("::")
        .append(row.go_id.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("cellular component"),
            value=row.go_term,
            source=value_expression("COMPARTMENTS"),
            # The resource states a GO identifier, but a few of its identifiers
            # are obsolete aliases the graph's GO file does not publish as terms,
            # so the graph carries the identifier in the key and states no term.
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="compartments_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The compartments_human_rows relation fulfils the annotation use as "
                "one cellular component the resource states for a protein: each row "
                "supplies one annotation, keyed by the protein and the resource's GO "
                "identifier, carrying the term's name.",
                limitations=(
                    Limitation(
                        "The resource states a GO identifier, but the graph states no "
                        "vocabulary term for it because a few of the resource's "
                        "identifiers are obsolete aliases its GO file does not "
                        "publish; the identifier is carried in the key."
                    ),
                ),
            ),
            claims=(Claim("One protein and term row produces one annotation node."),),
        ),
    ),
)
