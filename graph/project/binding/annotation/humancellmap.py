"""Bind the prey rows to the annotation record."""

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
from project.relation.source.humancellmap.localizations import HumanCellMapRows


rows = HumanCellMapRows.row_source()


humancellmap_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("HCM:").append(
            row.symbol.alter_rows().drop_null()
        ),
        properties=AnnotationNode(
            label=value_expression("subcellular localization"),
            value=row.mmf_localization,
            source=value_expression("HumanCellMap"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="humancellmap_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The humancellmap_rows relation fulfils the annotation use as one thing "
                "the resource states about a protein: each row supplies one annotation, "
                "keyed by the symbol, covering every protein the resource states.",
                limitations=(
                    Limitation(
                        "The value is the resource's own multi-localization name; the "
                        "second method's localization and the identifiers are not "
                        "carried."
                    ),
                ),
            ),
            claims=(Claim("One prey row produces one annotation node."),),
        ),
    ),
)
