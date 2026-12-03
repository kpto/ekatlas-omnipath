"""Bind the metabolite-protein links to the INTERACTS_WITH edge."""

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
from project.relation.derived.mrclinksdb_links.relation import MrclinksdbLinks


links = MrclinksdbLinks.row_source()


mrclinksdb_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=links,
    bind=lambda row: EdgeValues(
        build_key=row.metabolite_key.append("::INTERACTS_WITH::")
        .append(row.protein_key)
        .append("::MrLinkDB"),
        source_build_key=row.metabolite_key,
        target_build_key=row.protein_key,
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=value_expression(None, logical_type=NullableType(STR)),
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("MrLinkDB"),
            reference=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="mrclinksdb_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The mrclinksdb_links relation fulfils the INTERACTS_WITH use as the "
                "link between a metabolite and a protein the resource records it "
                "binding: each row supplies one edge, keyed by the metabolite's "
                "identifier and the protein's accession, covering every human link the "
                "resource states.",
                limitations=(
                    Limitation(
                        "The edge carries no method and no reference; the resource "
                        "states the pair and not how it was shown."
                    ),
                ),
            ),
            claims=(Claim("One link row produces one INTERACTS_WITH edge."),),
        ),
    ),
)
