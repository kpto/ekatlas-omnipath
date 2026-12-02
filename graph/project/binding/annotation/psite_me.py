"""Bind the methylation site rows to the annotation record."""

from ekatlas import (
    STR, BindingOptions, Claim, Limitation, Meaning, NodeValues, NullableType,
    Purpose, node_binding, value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.source.psite_me.sites import MethylationSiteRows


sites = MethylationSiteRows.row_source()


psite_me_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=sites,
    bind=lambda row: NodeValues(
        build_key=value_expression("PSITE_ME:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::")
        .append(row.mod_rsd.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("methylation site"),
            value=row.mod_rsd,
            source=value_expression("PhosphoSitePlus"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="psite_me_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The psite_me_sites relation fulfils the annotation use as one thing the "
                "resource states about a protein: each row supplies one annotation, "
                "keyed by the protein and the modified residue, covering every human "
                "site the file states.",
                limitations=(
                    Limitation(
                        "The residue and the kind of modification are the resource's "
                        "own notation and are stated in no vocabulary, so the "
                        "annotation carries no term."
                    ),
                ),
            ),
            claims=(Claim("One site row produces one annotation node."),),
        ),
    ),
)
