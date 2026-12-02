"""Bind the symbol-keyed normalised sites to the MODIFIES edge."""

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
from project.relation.derived.protmapper_symbol_modifications.relation import (
    ProtmapperSymbolModifications,
)


modifications = ProtmapperSymbolModifications.row_source()


protmapper_symbol_modifies_binding = edge_binding(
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
    name="protmapper_symbol_modifies",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The protmapper_symbol_modifications relation fulfils the MODIFIES use "
                "as the link from the enzyme to the residue it modifies on a protein, "
                "in the symbol system: each row supplies one edge, keyed by the enzyme "
                "symbol, the substrate symbol and the residue, covering every "
                "normalised site whose gene names the resource resolves.",
                limitations=(
                    Limitation(
                        "The edge duplicates the accession-keyed edge from the same "
                        "source for the same site; the two key the site in two systems "
                        "and the identity relation does not yet join them."
                    ),
                ),
            ),
            claims=(Claim("One normalised site yields one symbol-keyed edge."),),
        ),
    ),
)
