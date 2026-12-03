"""Bind the phosphosite resource's enzyme-substrate pairs to the MODIFIES edge."""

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
from project.relation.derived.phosphosite_modifications.relation import (
    PhosphositeModifications,
)


modifications = PhosphositeModifications.row_source()


phosphosite_modifies_binding = edge_binding(
    target=ModifiesEdge,
    rows=modifications,
    bind=lambda row: EdgeValues(
        build_key=row.enzyme_key.append("::MODIFIES::")
        .append(row.substrate_key)
        .append("::PhosphoSitePlus"),
        source_build_key=row.enzyme_key,
        target_build_key=row.substrate_key,
        properties=ModifiesEdge(
            residue=value_expression(None, logical_type=NullableType(STR)),
            organism=value_expression(None, logical_type=NullableType(STR)),
            asserted_by=value_expression("PhosphoSitePlus"),
        ),
    ),
    name="phosphosite_modifies",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The phosphosite_modifications relation fulfils the MODIFIES use as the "
                "link from an enzyme to a protein it modifies: each row supplies one "
                "edge, keyed by the two accessions and the source, covering every pair "
                "the resource relates.",
                limitations=(
                    Limitation(
                        "The resource states the site and the modification through "
                        "shared references the graph does not resolve, so the edge "
                        "carries no residue and contributes to the pair reading only."
                    ),
                ),
            ),
            claims=(Claim("One enzyme-substrate pair yields one MODIFIES edge."),),
        ),
    ),
)
