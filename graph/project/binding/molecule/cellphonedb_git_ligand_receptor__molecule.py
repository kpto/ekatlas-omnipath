"""Bind the protein pairs to the LIGAND_RECEPTOR edge."""

from ekatlas import (
    BindingOptions, Claim, EdgeValues, Limitation, Meaning, Purpose,
    edge_binding, value_expression,
)

from project.graph.molecule.ligand_receptor__molecule import LigandReceptorEdge
from project.relation.source.cellphonedb_git.pairs import CellphonedbGitPairs


rows = CellphonedbGitPairs.row_source()


cellphonedb_git_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("UNIPROT:")
        .append(row.partner_a.alter_rows().drop_null())
        .append("::LIGAND_RECEPTOR::UNIPROT:")
        .append(row.partner_b.alter_rows().drop_null())
        .append("::CellPhoneDB"),
        source_build_key=value_expression("UNIPROT:").append(
            row.partner_a.alter_rows().drop_null()
        ),
        target_build_key=value_expression("UNIPROT:").append(
            row.partner_b.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("CellPhoneDB"),
        ),
    ),
    name="cellphonedb_git_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cellphonedb_git_pairs relation fulfils the LIGAND_RECEPTOR use as the link "
                "from a ligand to the receptor the resource pairs it with: each row "
                "supplies one edge, keyed by the two accessions and the source.",
                limitations=(
                    Limitation(
                        "The pair is keyed in the accession system the resource states, "
                        "not in the symbol system the other ligand-receptor sources use."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)
