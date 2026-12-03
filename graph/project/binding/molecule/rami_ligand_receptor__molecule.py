"""Bind the resource's ligand-receptor pairs to the LIGAND_RECEPTOR edge."""

from ekatlas import (
    BindingOptions, Claim, EdgeValues, Limitation, Meaning, Purpose,
    edge_binding, value_expression,
)

from project.graph.molecule.ligand_receptor__molecule import LigandReceptorEdge
from project.relation.source.rami.pairs import RamiPairs


rows = RamiPairs.row_source()


rami_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.ligand_approvedsymbol.alter_rows().drop_null())
        .append("::LIGAND_RECEPTOR::HGNC:")
        .append(row.receptor_approvedsymbol.alter_rows().drop_null())
        .append("::FANTOM5"),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_approvedsymbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_approvedsymbol.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("FANTOM5"),
        ),
    ),
    name="rami_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The rami_pairs relation fulfils the LIGAND_RECEPTOR use as the link "
                "from a ligand to the receptor the resource pairs it with: each row "
                "supplies one edge, keyed by the two symbols and the source.",
                limitations=(
                    Limitation(
                        "The resource aggregates several databases; the edge does not "
                        "say which one carried the pair."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)
