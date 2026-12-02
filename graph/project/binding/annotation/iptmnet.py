"""Bind the modification-site rows to the annotation record."""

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
from project.relation.source.iptmnet.ptm_sites import IptmnetSites


sites = IptmnetSites.row_source()


iptmnet_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=sites,
    bind=lambda row: NodeValues(
        build_key=value_expression("IPTMNET:")
        .append(row.accession.alter_rows().drop_null())
        .append("::")
        .append(row.residue.alter_rows().drop_null())
        .append("::")
        .append(row.modification_type.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("modification site"),
            value=row.residue.alter_rows().drop_null()
            .append(" ")
            .append(row.modification_type.alter_rows().drop_null()),
            source=value_expression("IPTMnet"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="iptmnet_modification_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The iptmnet_sites relation fulfils the annotation use as one thing "
                "the resource states about a protein: each row supplies one "
                "annotation, keyed by the protein, the residue and the kind of "
                "modification, covering every site the resource states for human "
                "proteins.",
                limitations=(
                    Limitation(
                        "The kind of modification is the resource's own word and is "
                        "stated in no vocabulary, so the annotation carries no term."
                    ),
                ),
            ),
            claims=(Claim("One site row produces one annotation node."),),
        ),
    ),
)
