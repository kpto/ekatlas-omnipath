"""Bind the protein-tissue abundances to the HAS_EXPRESSION edge."""

from ekatlas import (
    BindingOptions, Claim, EdgeValues, Limitation, Meaning, Purpose,
    edge_binding, value_expression,
)

from project.graph.molecule.has_expression__annotation import HasExpressionEdge
from project.relation.derived.proteomemap_abundances.relation import (
    ProteomeMapAbundances,
)


abundances = ProteomeMapAbundances.row_source()


proteomemap_has_expression_binding = edge_binding(
    target=HasExpressionEdge,
    rows=abundances,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.accession)
        .append("::HAS_EXPRESSION::PROTEOMEMAP:")
        .append(row.accession)
        .append("::")
        .append(row.tissue),
        source_build_key=value_expression("UNIPROT:").append(
            row.accession
        ),
        target_build_key=value_expression("PROTEOMEMAP:")
        .append(row.accession)
        .append("::")
        .append(row.tissue),
        properties=HasExpressionEdge(),
    ),
    name="proteomemap_has_expression",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The proteomemap_abundances relation fulfils the HAS_EXPRESSION use as the link from a protein to the abundance the resource states for it in a tissue: each row supplies one edge, keyed by the protein and the tissue, covering every abundance the matrix states.",
                limitations=(
                    Limitation("A row whose accession or tissue is absent supplies no edge."),
                ),
            ),
            claims=(Claim("One abundance row produces one HAS_EXPRESSION edge."),),
        ),
    ),
)
