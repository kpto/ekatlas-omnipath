"""Bind the authority's PDB pairs to the HAS_STRUCTURE edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.has_structure__structure import HasStructureEdge
from project.relation.source.uniprot_pdb.pairs import UniprotPdbPairs


rows = UniprotPdbPairs.row_source()


uniprot_pdb_has_structure_binding = edge_binding(
    target=HasStructureEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("PDB:")
        .append(row.pdb.alter_rows().drop_null())
        .append("::HAS_STRUCTURE::UNIPROT:")
        .append(row.accession.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT:").append(
            row.accession.alter_rows().drop_null()
        ),
        target_build_key=value_expression("PDB:").append(
            row.pdb.alter_rows().drop_null()
        ),
        properties=HasStructureEdge(),
    ),
    name="uniprot_pdb_has_structure",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The uniprot_pdb_pairs relation fulfils the HAS_STRUCTURE use as the "
                "link from a protein to a PDB entry the authority maps it to: each row "
                "supplies one edge, keyed by the entry and the accession.",
                limitations=(
                    Limitation(
                        "The edge names a chainless entry; the authority's listing "
                        "states an entry and not the chain the protein occupies."
                    ),
                ),
            ),
            claims=(Claim("One entry and accession row produces one edge."),),
        ),
    ),
)
