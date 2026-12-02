"""Bind the MIMP site rows to the MODIFIES edge."""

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
from project.relation.derived.mimp_modifications.relation import MimpModifications


modifications = MimpModifications.row_source()


mimp_modifies_binding = edge_binding(
    target=ModifiesEdge,
    rows=modifications,
    bind=lambda row: EdgeValues(
        build_key=row.enzyme_key.append("::MODIFIES::")
        .append(row.substrate_key)
        .append("::")
        .append(row.residue),
        source_build_key=row.enzyme_key,
        target_build_key=row.substrate_key,
        properties=ModifiesEdge(
            residue=row.residue,
            organism=value_expression(None, logical_type=NullableType(STR)),
            asserted_by=value_expression("MIMP"),
        ),
    ),
    name="mimp_modifies",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The mimp_modifications relation fulfils the MODIFIES use as the link "
                "from the enzyme to the residue it modifies on a protein: each row "
                "supplies one edge, keyed by the enzyme, the substrate and the "
                "residue, covering every pair and residue the resource's sites state.",
                limitations=(
                    Limitation(
                        "The edge names the resource that collected the site, not the "
                        "database it was collected from; it states no organism and no "
                        "reference."
                    ),
                ),
            ),
            claims=(Claim("One site's kinase row yields one MODIFIES edge."),),
        ),
    ),
)
