"""Bind the authority's PDB pairs to the structure record."""

from ekatlas import (
    STR,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    NullableType,
    Purpose,
    node_binding,
    value_expression,
)

from project.graph.structure.node import StructureNode
from project.relation.source.uniprot_pdb.pairs import UniprotPdbPairs


rows = UniprotPdbPairs.row_source()


uniprot_pdb_structure_binding = node_binding(
    target=StructureNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("PDB:").append(row.pdb.alter_rows().drop_null()),
        properties=StructureNode(
            pdb_id=row.pdb,
            # The listing states no chain, so the record carries none: it is a
            # different record from a chain the other source maps to a protein.
            chain=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="uniprot_pdb_structure",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The uniprot_pdb_pairs relation fulfils the structure use as one PDB "
                "entry the authority records, with no chain stated: each row supplies "
                "one record, keyed by the entry.",
                limitations=(
                    Limitation(
                        "The record carries no chain because the listing states none; "
                        "a chain the other structure source maps to a protein is a "
                        "separate record."
                    ),
                ),
            ),
            claims=(Claim("One entry row yields one chainless structure record."),),
        ),
    ),
)
