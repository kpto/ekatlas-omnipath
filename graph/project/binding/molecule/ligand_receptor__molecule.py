"""Bind the ligand-receptor rows to the LIGAND_RECEPTOR edge."""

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

from project.graph.molecule.ligand_receptor__molecule import LigandReceptorEdge
from project.relation.source.embrace.pairs import EmbracePairs
from project.relation.source.talklr.pairs import TalklrPairs
from project.relation.source.connectomedb2020.ligand_receptor import (
    ConnectomeDbPairs,
)


pairs = ConnectomeDbPairs.row_source()


ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=pairs,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_gene_symbol.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor_gene_symbol.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_gene_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_gene_symbol.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=row.ligand_location,
        ),
    ),
    name="connectomedb_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ligand_receptor relation fulfils the LIGAND_RECEPTOR use as the "
                "link from a ligand to the receptor the source records with it: each "
                "row supplies one edge, keyed by the two gene symbols, covering every "
                "pair the source states and carrying the location it records for the "
                "ligand.",
                limitations=(
                    Limitation(
                        "A row whose ligand or receptor symbol is absent supplies no "
                        "edge, and the edge carries no reference because the source "
                        "writes it inside markup the graph does not read."
                    ),
                ),
            ),
            claims=(
                Claim("One ligand-receptor row produces one edge."),
            ),
        ),
    ),
)


workbook_pairs = EmbracePairs.row_source()


workbook_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=workbook_pairs,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_symbol.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor_symbol.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_symbol.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(ligand_location=value_expression("unstated")),
    ),
    name="embrace_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ligand_receptor_pairs relation fulfils the LIGAND_RECEPTOR use as "
                "the link from a ligand to the receptor the workbook pairs it with: "
                "each row supplies one edge, keyed by the two gene symbols, covering "
                "every pair the workbook states, and carrying unstated for the "
                "location because the workbook records none.",
                limitations=(
                    Limitation(
                        "A row whose ligand or receptor symbol is absent supplies no "
                        "edge; the workbook states mouse symbols, so its pairs do not "
                        "merge with a human source's pairs for the same genes."
                    ),
                ),
            ),
            claims=(Claim("One workbook row produces one edge."),),
        ),
    ),
)


talklr_pairs = TalklrPairs.row_source()


talklr_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=talklr_pairs,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_approvedsymbol.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor_approvedsymbol.alter_rows().drop_null()),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_approvedsymbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_approvedsymbol.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(ligand_location=value_expression("unstated")),
    ),
    name="talklr_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The talklr_pairs relation fulfils the LIGAND_RECEPTOR use as the "
                "link from a ligand to the receptor the resource pairs it with: each "
                "row supplies one edge, keyed by the two approved symbols, "
                "covering every pair the resource states, and carrying unstated for the "
                "location because the resource records none.",
                limitations=(
                    Limitation(
                        "A row whose ligand or receptor symbol is absent supplies no "
                        "edge; the resource's support columns and reference are not read."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)
