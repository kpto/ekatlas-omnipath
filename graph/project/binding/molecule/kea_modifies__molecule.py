"""Bind the KEA kinase-substrate rows to the MODIFIES edge."""

from ekatlas import (
    STR,
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    NullableType,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.modifies__molecule import ModifiesEdge
from project.relation.derived.kea_modifications.relation import KeaModifications


modifications = KeaModifications.row_source()


kea_modifies_binding = edge_binding(
    target=ModifiesEdge,
    rows=modifications,
    bind=lambda row: EdgeValues(
        build_key=row.enzyme_key.append("::MODIFIES::")
        .append(row.substrate_key)
        .append("::")
        .append(row.residue)
        .append("::")
        .append(row.attributed_to),
        source_build_key=row.enzyme_key,
        target_build_key=row.substrate_key,
        properties=ModifiesEdge(
            residue=row.residue,
            organism=value_expression(None, logical_type=NullableType(STR)),
            asserted_by=row.attributed_to,
        ),
    ),
    name="kea_modifies",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The kea_modifications relation fulfils the MODIFIES use as the link "
                "from the enzyme to the residue it modifies on a protein: each row "
                "supplies one edge, keyed by the enzyme, the substrate, the residue "
                "and the database the resource attributes it to, covering every pair "
                "and residue the resource states.",
                limitations=(
                    Limitation(
                        "The resource collects the rows from several databases and the "
                        "edge names the one it took the row from, not the resource "
                        "itself; the edge states no organism and no reference."
                    ),
                ),
            ),
            claims=(Claim("One kinase-substrate row yields one MODIFIES edge."),),
        ),
    ),
)
