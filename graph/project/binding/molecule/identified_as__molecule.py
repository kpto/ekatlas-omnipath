"""Bind the identity links to the IDENTIFIED_AS edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
)

from project.graph.molecule.identified_as__molecule import IdentifiedAsEdge
from project.relation.derived.molecule_identity.relation import MoleculeIdentity


links = MoleculeIdentity.row_source()


identified_as_binding = edge_binding(
    target=IdentifiedAsEdge,
    rows=links,
    bind=lambda row: EdgeValues(
        build_key=row.source_symbol.append("::IDENTIFIED_AS::").append(
            row.canonical_symbol
        ),
        source_build_key=row.source_symbol,
        target_build_key=row.canonical_symbol,
        properties=IdentifiedAsEdge(),
    ),
    name="uniprot_idmap_identified_as",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The molecule_identity relation fulfils the IDENTIFIED_AS use as the "
                "link from a molecule key to the canonical key it resolves to: each "
                "row supplies one edge, keyed by the two keys, covering every "
                "cross-reference the authority states for the systems the graph reads.",
                limitations=(
                    Limitation(
                        "The edge states identity of keys as the authority curates it; "
                        "it carries no evidence and no confidence."
                    ),
                ),
            ),
            claims=(Claim("One identity row produces one IDENTIFIED_AS edge."),),
        ),
    ),
)
