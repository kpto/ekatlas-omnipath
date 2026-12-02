"""Bind the normalised modification sites to the MODIFIES edge."""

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
from project.relation.derived.protmapper_modifications.relation import (
    ProtmapperModifications,
)


modifications = ProtmapperModifications.row_source()


protmapper_modifies_binding = edge_binding(
    target=ModifiesEdge,
    rows=modifications,
    bind=lambda row: EdgeValues(
        build_key=row.enzyme_key.append("::MODIFIES::")
        .append(row.substrate_key)
        .append("::")
        .append(row.residue)
        .append("::ProtMapper"),
        source_build_key=row.enzyme_key,
        target_build_key=row.substrate_key,
        properties=ModifiesEdge(
            residue=row.residue,
            organism=value_expression(None, logical_type=NullableType(STR)),
            asserted_by=value_expression("ProtMapper"),
        ),
    ),
    name="protmapper_modifies",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The protmapper_modifications relation fulfils the MODIFIES use as the "
                "link from the enzyme to the residue it modifies on a protein: each row "
                "supplies one edge, keyed by the enzyme, the substrate and the residue, "
                "covering every normalised site and carrying the residue.",
                limitations=(
                    Limitation(
                        "The edge states no organism and no reference; the resource "
                        "normalised the site from several text-mined mentions whose "
                        "provenance the edge does not carry."
                    ),
                ),
            ),
            claims=(Claim("One normalised site yields one MODIFIES edge."),),
        ),
    ),
)
