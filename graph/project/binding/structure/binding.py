"""Bind the structure-chain rows to the structure record."""

from ekatlas import (
    BindingOptions, Claim, Limitation, Meaning, NodeValues, Purpose,
    node_binding, value_expression,
)

from project.graph.structure.node import StructureNode
from project.relation.source.pdb_chains.chains import PdbChainRows


chains = PdbChainRows.row_source()


structure_binding = node_binding(
    target=StructureNode,
    rows=chains,
    bind=lambda row: NodeValues(
        build_key=value_expression("PDB:")
        .append(row.pdb.alter_rows().drop_null())
        .append(":")
        .append(row.chain.alter_rows().drop_null()),
        properties=StructureNode(pdb_id=row.pdb, chain=row.chain),
    ),
    name="pdb_chain_structure",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The chains relation fulfils the structure use as one structure chain: each row supplies one record, keyed by the entry and chain, covering every chain the table states once.",
                limitations=(
                    Limitation("Two proteins mapping to one chain share one record."),
                ),
            ),
            claims=(Claim("One chain row yields one structure record."),),
        ),
    ),
)
