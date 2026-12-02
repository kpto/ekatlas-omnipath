"""Bind the kinase-substrate sites to the MODIFIES edge."""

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
from project.relation.derived.phosnw_modifications.relation import (
    PhosnwModifications,
)


modifications = PhosnwModifications.row_source()


phosnw_modifies_binding = edge_binding(
    target=ModifiesEdge,
    rows=modifications,
    bind=lambda row: EdgeValues(
        build_key=row.enzyme_key.append("::MODIFIES::")
        .append(row.substrate_key)
        .append("::")
        .append(row.residue)
        .append("::PhosphoNetworks"),
        source_build_key=row.enzyme_key,
        target_build_key=row.substrate_key,
        properties=ModifiesEdge(
            residue=row.residue,
            organism=value_expression(None, logical_type=NullableType(STR)),
            asserted_by=value_expression("PhosphoNetworks"),
        ),
    ),
    name="phosnw_modifies",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The phosnw_modifications relation fulfils the MODIFIES use as the link "
                "from a kinase to the residue it phosphorylates on a protein: each row "
                "supplies one edge, keyed by the kinase, the substrate and the residue, "
                "covering every site the resource states.",
                limitations=(
                    Limitation(
                        "The edge states no organism and no reference; the score the "
                        "resource states is not carried."
                    ),
                ),
            ),
            claims=(Claim("One kinase-substrate site yields one MODIFIES edge."),),
        ),
    ),
)
