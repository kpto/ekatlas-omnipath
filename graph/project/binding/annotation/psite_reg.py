"""Bind the regulatory-site rows to the annotation record."""

from ekatlas import (
    STR, BindingOptions, Claim, Limitation, Meaning, NodeValues, NullableType,
    Purpose, node_binding, value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.source.psite_reg.sites import PsiteRegulatorySites


sites = PsiteRegulatorySites.row_source()


psite_regulatory_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=sites,
    bind=lambda row: NodeValues(
        build_key=value_expression("PSITE_REG:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::")
        .append(row.mod_rsd.alter_rows().drop_null()),
        properties=AnnotationNode(
            label=value_expression("regulatory site"),
            value=row.mod_rsd,
            source=value_expression("PhosphoSitePlus"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="psite_regulatory_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The regulatory_sites relation fulfils the annotation use as one thing "
                "the resource states about a protein: each row supplies one annotation, "
                "keyed by the protein and the residue, covering every human site the "
                "file states.",
                limitations=(
                    Limitation(
                        "The residue and the kind of modification are the resource's own "
                        "notation, so the annotation carries no term."
                    ),
                ),
            ),
            claims=(Claim("One regulatory site row produces one annotation node."),),
        ),
    ),
)


functions = sites.where(lambda row: row.on_function.alter_rows().drop_null().equals("").not_())


psite_regulatory_function_binding = node_binding(
    target=AnnotationNode,
    rows=functions,
    bind=lambda row: NodeValues(
        build_key=value_expression("PSITE_REG:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::")
        .append(row.mod_rsd.alter_rows().drop_null())
        .append("::function"),
        properties=AnnotationNode(
            label=value_expression("site function"),
            value=row.on_function,
            source=value_expression("PhosphoSitePlus"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="psite_regulatory_function_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The regulatory_sites relation fulfils the annotation use a second time "
                "as the function the resource reports a site to affect: each row that "
                "states one supplies an annotation, keyed by the protein, the residue "
                "and the kind of statement.",
                limitations=(
                    Limitation(
                        "The function is the curators' free text and is stated in no "
                        "vocabulary, so the annotation carries no term."
                    ),
                ),
            ),
            claims=(Claim("One site that states a function produces one annotation."),),
        ),
    ),
)
