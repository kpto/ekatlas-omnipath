"""Bind the ubiquitination-site rows to the HAS_ANNOTATION edge."""

from ekatlas import (
    FLOAT,
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    NullableType,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.has_annotation__annotation import HasAnnotationEdge
from project.relation.source.psite_ub.sites import PsiteUbiquitinationSites


sites = PsiteUbiquitinationSites.row_source()


psite_ubiquitination_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=sites,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::PSITE_UB:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::")
        .append(row.mod_rsd.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT:").append(
            row.acc_id.alter_rows().drop_null()
        ),
        target_build_key=value_expression("PSITE_UB:")
        .append(row.acc_id.alter_rows().drop_null())
        .append("::")
        .append(row.mod_rsd.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="psite_ubiquitination_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ubiquitination_sites relation fulfils the HAS_ANNOTATION use as "
                "the link from a protein to a site the resource states on it: each row "
                "supplies one edge, keyed by the protein and the annotation, covering "
                "every human site the file states.",
                limitations=(
                    Limitation(
                        "A row whose accession or residue is absent supplies no edge; "
                        "the edge carries no score."
                    ),
                ),
            ),
            claims=(Claim("One site row produces one HAS_ANNOTATION edge."),),
        ),
    ),
)
