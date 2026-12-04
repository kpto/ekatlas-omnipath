"""Bind the database's entries to the HAS_ANNOTATION edge."""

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
from project.relation.source.topdb.entries import TopdbEntries


rows = TopdbEntries.row_source()


topdb_has_annotation_binding = edge_binding(
    target=HasAnnotationEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT_ENTRY:")
        .append(row.ID.alter_rows().drop_null())
        .append("::HAS_ANNOTATION::TOPDB:")
        .append(row.ID.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT_ENTRY:").append(
            row.ID.alter_rows().drop_null()
        ),
        target_build_key=value_expression("TOPDB:").append(
            row.ID.alter_rows().drop_null()
        ),
        properties=HasAnnotationEdge(
            score=value_expression(None, logical_type=NullableType(FLOAT))
        ),
    ),
    name="topdb_has_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The topdb_entries relation fulfils the HAS_ANNOTATION use as the "
                "link from a protein to the topology the database states for it: each "
                "row supplies one edge, keyed by the entry's name; the entry name is "
                "resolved to an accession by the knowledgebase's entry-name link.",
                limitations=(
                    Limitation(
                        "The edge carries no score; the molecule is the entry name, "
                        "not an accession, because the entry states no accession."
                    ),
                ),
            ),
            claims=(Claim("One entry row produces one edge."),),
        ),
    ),
)
