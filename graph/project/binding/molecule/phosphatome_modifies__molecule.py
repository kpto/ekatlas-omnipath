"""Bind the phosphatome resource's enzyme-substrate rows to the MODIFIES edge."""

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
from project.relation.derived.phosphatome_modifications.relation import (
    PhosphatomeModifications,
)


modifications = PhosphatomeModifications.row_source()


phosphatome_modifies_binding = edge_binding(
    target=ModifiesEdge,
    rows=modifications,
    bind=lambda row: EdgeValues(
        build_key=row.enzyme_key.append("::MODIFIES::")
        .append(row.substrate_key)
        .append("::")
        .append(row.residue)
        .append("::Phosphatome"),
        source_build_key=row.enzyme_key,
        target_build_key=row.substrate_key,
        properties=ModifiesEdge(
            residue=row.residue,
            organism=value_expression(None, logical_type=NullableType(STR)),
            asserted_by=value_expression("Phosphatome"),
        ),
    ),
    name="phosphatome_modifies",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The phosphatome_modifications relation fulfils the MODIFIES use as the "
                "link from an enzyme to a substrate it acts on at a residue: each row "
                "supplies one edge, keyed by the enzyme, substrate, residue and source, "
                "covering every relation the resource curates.",
                limitations=(
                    Limitation(
                        "The resource curates kinases and phosphatases together, so the "
                        "edge does not say which kind of action the enzyme takes."
                    ),
                ),
            ),
            claims=(Claim("One enzyme and substrate row produces one edge."),),
        ),
    ),
)
