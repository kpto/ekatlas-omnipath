"""Bind the enzyme-substrate rows to the MODIFIES edge."""

from ekatlas import (
    FLOAT, STR, BindingOptions, Claim, EdgeValues, Limitation, Meaning,
    NullableType, Purpose, edge_binding, value_expression,
)

from project.graph.molecule.modifies__molecule import ModifiesEdge
from project.relation.source.dbptm.substrates import DbptmSubstrates


rows = DbptmSubstrates.row_source()


dbptm_modifies_binding = edge_binding(
    target=ModifiesEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HGNC:")
        .append(row.kinase.alter_rows().drop_null())
        .append("::MODIFIES::UNIPROT:")
        .append(row.substrate.alter_rows().drop_null())
        .append("::")
        .append(row.resnum.alter_rows().drop_null())
        .append("::dbPTM"),
        source_build_key=value_expression("HGNC:").append(
            row.kinase.alter_rows().drop_null()
        ),
        target_build_key=value_expression("UNIPROT:").append(
            row.substrate.alter_rows().drop_null()
        ),
        properties=ModifiesEdge(
            residue=row.resaa,
            organism=value_expression(None, logical_type=NullableType(STR)),
            asserted_by=value_expression("dbPTM"),
        ),
    ),
    name="dbptm_modifies",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The enzyme_substrates relation fulfils the MODIFIES use as the link "
                "from an enzyme to the substrate residue it modifies: each row supplies "
                "one edge, keyed by the enzyme, substrate, residue and source.",
                limitations=(
                    Limitation(
                        "The enzyme is a gene symbol and the substrate an accession, so "
                        "the edge joins the two systems the row states."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)
