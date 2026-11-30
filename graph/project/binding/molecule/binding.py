"""Bind the molecules the relations name to the molecule record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.molecule.node import MoleculeNode
from project.relation.derived.molecules.relation import Molecules


molecule_binding = node_binding(
    target=MoleculeNode,
    rows=Molecules.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.symbol,
        properties=MoleculeNode(
            label=row.symbol,
            namespace=row.namespace,
        ),
    ),
    name="molecule",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The molecules relation fulfils the molecule use as the molecule a "
                "consumer starts from: each row supplies one node, keyed by the "
                "accession the sources state with its system, covering every molecule "
                "the graph's relations name, once each.",
                limitations=(
                    Limitation(
                        "A molecule is one node per accession system; the graph does "
                        "not yet resolve two systems' accessions for one molecule."
                    ),
                ),
            ),
            claims=(Claim("One molecule row yields one molecule node."),),
        ),
    ),
)
