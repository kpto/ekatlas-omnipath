"""Bind the death-domain interaction rows to the INTERACTS_WITH edge."""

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
from project.relation.source.death.pairs import DeathPairs


rows = DeathPairs.row_source()


death_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.proteina.alter_rows().drop_null())
        .append("::INTERACTS_WITH::HGNC:")
        .append(row.proteinb.alter_rows().drop_null())
        .append("::")
        .append(row.references.default_to(""))
        .append("::DEATHDOMAIN"),
        source_build_key=value_expression("HGNC:").append(
            row.proteina.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.proteinb.alter_rows().drop_null()
        ),
        properties=InteractsWithEdge(
            detection_method=row.methods,
            detection_method_term=value_expression("unstated"),
            interaction_kind=value_expression(None, logical_type=NullableType(STR)),
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("DeathDomain"),
            reference=row.references,
        ),
    ),
    name="death_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The death_pairs relation fulfils the INTERACTS_WITH use as the link "
                "between two proteins a curated death-domain interactome records as "
                "interacting: each row supplies one edge, keyed by the two symbols, "
                "the references and the source, covering every pair the resource "
                "records and carrying the methods the resource lists.",
                limitations=(
                    Limitation(
                        "The edge states the resource's own method list and not a "
                        "detection-method vocabulary; the resource records no direction "
                        "and no interaction type."
                    ),
                ),
            ),
            claims=(Claim("One interactome row produces one edge."),),
        ),
    ),
)
