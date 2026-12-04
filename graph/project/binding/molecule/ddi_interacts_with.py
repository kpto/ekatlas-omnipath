"""Bind the resolved domain pair rows to the INTERACTS_WITH edge."""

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
from project.relation.derived.ddi_pairs.relation import DdiPairs


rows = DdiPairs.row_source()


ddi_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.protein_a)
        .append("::INTERACTS_WITH::UNIPROT:")
        .append(row.protein_b)
        .append("::")
        .append(row.pdb)
        .append("::THREEDID"),
        source_build_key=value_expression("UNIPROT:").append(row.protein_a),
        target_build_key=value_expression("UNIPROT:").append(row.protein_b),
        properties=InteractsWithEdge(
            detection_method=value_expression(None, logical_type=NullableType(STR)),
            detection_method_term=value_expression("unstated"),
            interaction_kind=value_expression("physical"),
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("3did"),
            reference=row.pdb,
        ),
    ),
    name="ddi_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ddi_pairs relation fulfils the INTERACTS_WITH use as the link "
                "between two proteins a structure shows two domain families in contact "
                "between: each row supplies one edge, keyed by the two accessions and "
                "the structure, covering every pair whose two chains resolve and "
                "carrying the structure as the reference.",
                limitations=(
                    Limitation(
                        "The edge states the structural contact and not a detection "
                        "method text; the resource states no direction and no effect."
                    ),
                    Limitation(
                        "The resource's interaction score is not carried, because the "
                        "edge states no score."
                    ),
                ),
            ),
            claims=(Claim("One structure and protein pair produces one edge."),),
        ),
    ),
)
