"""Bind the modification-site rows to the HAS_ANNOTATION edge."""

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
from project.relation.source.iptmnet.ptm_sites import IptmnetSites


sites = IptmnetSites.row_source()


iptmnet_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=sites,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.accession.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::IPTMNET:")
        .append(row.accession.alter_rows().drop_null())
        .append("::")
        .append(row.residue.alter_rows().drop_null())
        .append("::")
        .append(row.modification_type.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT:").append(
            row.accession.alter_rows().drop_null()
        ),
        target_build_key=value_expression("IPTMNET:")
        .append(row.accession.alter_rows().drop_null())
        .append("::")
        .append(row.residue.alter_rows().drop_null())
        .append("::")
        .append(row.modification_type.alter_rows().drop_null()),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="iptmnet_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The iptmnet_sites relation fulfils the HAS_ANNOTATION use as the "
                "link from a protein to a site the resource reports on it: each row "
                "supplies one edge, keyed by the protein and the annotation, "
                "covering every human site the resource states.",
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
