"""Bind the kinase-substrate pairs to the MODIFIES edge."""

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
from project.relation.derived.phosphopoint_modifications.relation import (
    PhosphoPointModifications,
)


modifications = PhosphoPointModifications.row_source()


phosphopoint_modifies_binding = edge_binding(
    target=ModifiesEdge,
    rows=modifications,
    bind=lambda row: EdgeValues(
        build_key=row.enzyme_key.append("::MODIFIES::")
        .append(row.substrate_key)
        .append("::::PhosphoPoint"),
        source_build_key=row.enzyme_key,
        target_build_key=row.substrate_key,
        properties=ModifiesEdge(
            residue=value_expression(None, logical_type=NullableType(STR)),
            organism=value_expression(None, logical_type=NullableType(STR)),
            asserted_by=value_expression("PhosphoPoint"),
        ),
    ),
    name="phosphopoint_modifies",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The phosphopoint_modifications relation fulfils the MODIFIES use as the "
                "link from a kinase to a protein it phosphorylates: each row supplies "
                "one edge, keyed by the kinase and the substrate, covering every pair "
                "the resource relates.",
                limitations=(
                    Limitation(
                        "The resource states no residue, so the edge carries none and "
                        "contributes to the pair reading and not the residue reading."
                    ),
                ),
            ),
            claims=(Claim("One kinase-substrate row yields one MODIFIES edge."),),
        ),
    ),
)
