"""Bind the regulatory-site rows to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT, BindingOptions, Claim, EdgeValues, Limitation, Meaning, NullableType,
    Purpose, edge_binding, value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.source.psite_reg.sites import PsiteRegulatorySites


sites = PsiteRegulatorySites.row_source()
functions = sites.where(lambda row: row.on_function.alter_rows().drop_null().equals("").not_())


psite_regulatory_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=sites,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::PSITE_REG:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::")
        .append(row.mod_rsd.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT:").append(
            row.acc_id.alter_rows().drop_null()
        ),
        target_build_key=value_expression("PSITE_REG:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::")
        .append(row.mod_rsd.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="psite_regulatory_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The regulatory_sites relation fulfils the HAS_ANNOTATION use as the link from a protein to a site the resource states on it: each row supplies one edge, keyed by the protein and the annotation, covering every human site the file states.",
                limitations=(
                    Limitation("The edge carries no score."),
                ),
            ),
            claims=(Claim("One site row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)


psite_regulatory_function_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=functions,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::PSITE_REG:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::")
        .append(row.mod_rsd.alter_rows().drop_null())
        .append("::function"),
        source_build_key=value_expression("UNIPROT:").append(
            row.acc_id.alter_rows().drop_null()
        ),
        target_build_key=value_expression("PSITE_REG:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::")
        .append(row.mod_rsd.alter_rows().drop_null())
        .append("::function"),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="psite_regulatory_function_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The regulatory_sites relation fulfils the HAS_ANNOTATION use as the link from a protein to the function the resource reports for one of its sites: each row that states a function supplies one edge, keyed by the protein and the annotation.",
                limitations=(
                    Limitation("The edge carries no score."),
                ),
            ),
            claims=(Claim("One stated function produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
