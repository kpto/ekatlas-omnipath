"""Bind the self-renewal rows to the annotation record."""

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
from project.relation.source.kirouac2010_selfrenewal.rows import KirouacSelfRenewal


rows = KirouacSelfRenewal.row_source()


kirouac_selfrenewal_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("KIROUAC2010_SELF_RENEWAL:").append(
            row.symbol.alter_rows().drop_null()
        ),
        properties=AnnotationNode(
            label=value_expression("self-renewal screen"),
            value=row.localization.default_to("")
            .append("; self renewal ")
            .append(row.self_renewal.default_to(""))
            .append("; proliferation ")
            .append(row.proliferation.default_to("")),
            source=value_expression("Kirouac 2010"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="kirouac_selfrenewal_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The kirouac_selfrenewal relation fulfils the annotation use as one "
                "gene a self-renewal screen reports on: each row supplies one "
                "annotation, keyed by the gene, carrying its localisation class and its "
                "self-renewal and proliferation flags.",
                limitations=(
                    Limitation(
                        "The annotation carries the study's own screen flags; the "
                        "reference and the count are not carried."
                    ),
                ),
            ),
            claims=(Claim("One gene row produces one annotation node."),),
        ),
    ),
)
