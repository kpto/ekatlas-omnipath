"""Bind the kinase-substrate rows to the MODIFIES edge."""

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

from project.graph.molecule.modifies__molecule import ModifiesEdge
from project.relation.source.psite_kin.kinase_substrates import (
    PsiteKinaseSubstratesRows,
)


modifications = PsiteKinaseSubstratesRows.row_source()


modifies_binding = edge_binding(
    target=ModifiesEdge,
    rows=modifications,
    bind=lambda row: EdgeValues(
        build_key=row.kin_acc_id.alter_rows()
        .drop_null()
        .append("::MODIFIES::")
        .append(row.sub_acc_id.alter_rows().drop_null())
        .append("::")
        .append(row.sub_mod_rsd.alter_rows().drop_null()),
        source_build_key=value_expression("UNIPROT:").append(
            row.kin_acc_id.alter_rows().drop_null()
        ),
        target_build_key=value_expression("UNIPROT:").append(
            row.sub_acc_id.alter_rows().drop_null()
        ),
        properties=ModifiesEdge(
            residue=row.sub_mod_rsd,
            organism=row.sub_organism,
            asserted_by=value_expression("PhosphoSitePlus"),
        ),
    ),
    name="psite_kinase_substrates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The kinase_substrates relation fulfils the MODIFIES use as the link "
                "from the enzyme to the molecule whose residue it modifies: each row "
                "supplies one edge, keyed by the enzyme, substrate and residue, "
                "covering every modification the source states and carrying the "
                "residue and the organism the source gives.",
                limitations=(
                    Limitation(
                        "The edge carries no reference, because the source states "
                        "none; and it is stated for the organism the row gives, so a "
                        "rodent edge is not a human one."
                    ),
                ),
            ),
            claims=(Claim("One source modification row produces one MODIFIES edge."),),
        ),
    ),
)
