"""Bind the carrier-substrate rows to the annotation record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.derived.slc_substrates.relation import SlcSubstrates


rows = SlcSubstrates.row_source()


slc_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("SLC:")
        .append(row.hgnc_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.chebi_id.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("transport substrate"),
            value=row.chebi_term,
            source=value_expression("Meixner 2020 (SLC)"),
            term=row.chebi_term_id,
        ),
    ),
    name="slc_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The slc_substrates relation fulfils the annotation use as one substrate "
                "the resource states for a carrier: each row supplies one annotation, "
                "keyed by the carrier and the term, carrying the term's vocabulary "
                "identifier where the graph publishes it.",
                limitations=(
                    Limitation(
                        "A term the vocabulary does not define carries no identifier; the "
                        "subontology the resource states is not carried."
                    ),
                ),
            ),
            claims=(Claim("One carrier-substrate row produces one annotation node."),),
        ),
    ),
)
