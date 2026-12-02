"""Bind the phosphorylation site rows to the annotation record."""

from ekatlas import (
    STR, BindingOptions, Claim, Limitation, Meaning, NodeValues, NullableType,
    Purpose, node_binding, value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.source.psite_p.sites import PhosphorylationSiteRows


sites = PhosphorylationSiteRows.row_source()


psite_p_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=sites,
    bind=lambda row: NodeValues(
        build_key=value_expression("PSITE_P:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::")
        .append(row.mod_rsd.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("phosphorylation site"),
            value=row.mod_rsd,
            source=value_expression("PhosphoSitePlus"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="psite_p_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The psite_p_sites relation fulfils the annotation use as one thing the "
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
