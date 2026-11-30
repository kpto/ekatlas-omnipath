"""Bind the structure-chain rows to the HAS_STRUCTURE edge."""

from ekatlas import (
    BindingOptions, Claim, EdgeValues, Limitation, Meaning, Purpose,
    edge_binding, value_expression,
)

from project.graph.molecule.has_structure__structure import HasStructureEdge
from project.relation.source.pdb_chains.chains import PdbChainRows


chains = PdbChainRows.row_source()


has_structure_binding = edge_binding(
    target=HasStructureEdge,
    rows=chains,
    bind=lambda row: EdgeValues(
        build_key=value_expression("PDB:")
        .append(row.pdb.alter_rows().drop_null())
        .append(":")
        .append(row.chain.alter_rows().drop_null())
        .append("::HAS_STRUCTURE::")
        .append(row.sp_primary.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT:").append(
            row.sp_primary.alter_rows().drop_null()
        ),
        target_build_key=value_expression("PDB:")
        .append(row.pdb.alter_rows().drop_null())
        .append(":")
        .append(row.chain.alter_rows().drop_null()),
        properties=HasStructureEdge(),
    ),
    name="pdb_chain_has_structure",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The chains relation fulfils the HAS_STRUCTURE use as the link from a molecule to a structure chain that maps to it: each row supplies one edge, keyed by the entry, the chain and the accession, covering every mapping the table states.",
                limitations=(
                    Limitation("A row whose accession is absent supplies no edge."),
                ),
            ),
            claims=(Claim("One chain row produces one edge."),),
        ),
    ),
)
