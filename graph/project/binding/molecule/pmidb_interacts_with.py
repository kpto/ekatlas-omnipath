"""Bind the protein-metabolite interaction rows to the INTERACTS_WITH edge."""

from ekatlas import (
    STR,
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

from project.graph.molecule.interacts_with__molecule import InteractsWithEdge
from project.relation.source.pmidb.interactions import PmidbInteractions


rows = PmidbInteractions.row_source()


pmidb_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("KEGG:")
        .append(row.kegg.alter_rows().drop_null())
        .append("::INTERACTS_WITH::UNIPROT:")
        .append(row.uniprot_kb_id.alter_rows().drop_null())
        .append("::")
        .append(row.literature.default_to(""))
        .append("::PMIDB"),
        source_build_key=value_expression("KEGG:").append(
            row.kegg.alter_rows().drop_null()
        ),
        target_build_key=value_expression("UNIPROT:").append(
            row.uniprot_kb_id.alter_rows().drop_null()
        ),
        properties=InteractsWithEdge(
            detection_method=row.technology,
            detection_method_term=value_expression("unstated"),
            interaction_kind=value_expression(None, logical_type=NullableType(STR)),
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("PMIDB"),
            reference=row.literature,
        ),
    ),
    name="pmidb_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The pmidb_interactions relation fulfils the INTERACTS_WITH use as the "
                "link between a protein and a metabolite a proteomics resource records "
                "binding: each row supplies one edge, keyed by the metabolite, the "
                "accession, the reference and the source, covering every pair the "
                "resource calls an interaction and carrying the technology.",
                limitations=(
                    Limitation(
                        "The edge is keyed by the resource's own metabolite and "
                        "accession systems and states no interaction kind; the resource "
                        "records a mass-spectrometry verdict and not a direction."
                    ),
                ),
            ),
            claims=(Claim("One interaction row produces one edge."),),
        ),
    ),
)
