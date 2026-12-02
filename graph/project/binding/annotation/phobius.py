"""Bind the topology rows to the annotation record."""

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
from project.relation.source.phobius.topology import PhobiusRows


rows = PhobiusRows.row_source()


phobius_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("PHOBIUS:").append(
            row.uniprot_ac.alter_rows().drop_null()
        ),
        properties=AnnotationNode(
            label=value_expression("transmembrane segments"),
            value=row.tm,
            source=value_expression("Phobius"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="phobius_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The phobius_rows relation fulfils the annotation use as one thing the "
                "predictor states about a protein: each row supplies one annotation, "
                "keyed by the accession, covering every protein the predictor states.",
                limitations=(
                    Limitation(
                        "The value is the segment count; the signal-peptide flag and the "
                        "topology string are not carried."
                    ),
                ),
            ),
            claims=(Claim("One topology row produces one annotation node."),),
        ),
    ),
)
