"""Bind the resource's binding rows to the INTERACTS_WITH edge."""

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
from project.relation.derived.stitch_pairs.relation import StitchPairs


rows = StitchPairs.row_source()


stitch_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=row.symbol.append("::INTERACTS_WITH::PUBCHEM:")
        .append(row.chemical)
        .append("::STITCH"),
        source_build_key=row.symbol,
        target_build_key=value_expression("PUBCHEM:").append(row.chemical),
        properties=InteractsWithEdge(
            detection_method=value_expression("STITCH"),
            detection_method_term=value_expression("unstated"),
            interaction_kind=value_expression("binding"),
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("STITCH"),
            reference=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="stitch_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The stitch_pairs relation fulfils the INTERACTS_WITH use as the link "
                "between a gene's product and a chemical the resource records it "
                "binding: each row supplies one edge, keyed by the gene symbol and the "
                "compound identifier, covering every human binding whose protein "
                "resolves to a symbol.",
                limitations=(
                    Limitation(
                        "The pair is keyed by the gene symbol and the compound "
                        "identifier; the resource's own confidence is left, because the "
                        "edge carries no score."
                    ),
                ),
            ),
            claims=(Claim("One binding row produces one edge."),),
        ),
    ),
)
