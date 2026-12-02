"""Bind the component rows to the annotation record."""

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
from project.relation.source.adhesome_components.components import (
    AdhesomeComponentRows,
)


components = AdhesomeComponentRows.row_source()


adhesome_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=components,
    bind=lambda row: NodeValues(
        build_key=value_expression("ADHESOME:")
        .append(row.official_symbol.alter_rows().drop_null())
        .append("::category"),
        properties=AnnotationNode(
            label=value_expression("functional category"),
            value=row.functional_category,
            source=value_expression("Adhesome"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="adhesome_category_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The adhesome_components relation fulfils the annotation use as one "
                "thing the resource states about a protein: each row supplies one "
                "annotation, keyed by the protein and the kind of statement, covering "
                "every protein whose category the resource states.",
                limitations=(
                    Limitation(
                        "The category is the resource's own word and is stated in no "
                        "vocabulary, so the annotation carries no term."
                    ),
                ),
            ),
            claims=(Claim("One component row produces one annotation node."),),
        ),
    ),
)
