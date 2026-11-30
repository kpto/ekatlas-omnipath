"""Bind the role rows to the HAS_ROLE edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
)

from project.graph.molecule.has_role__role import HasRoleEdge
from project.relation.derived.intercellular_roles.relation import (
    IntercellularRoles,
)


roles = IntercellularRoles.row_source()


has_role_binding = edge_binding(
    target=HasRoleEdge,
    rows=roles,
    bind=lambda row: EdgeValues(
        build_key=row.symbol.append("::HAS_ROLE::").append(row.category),
        source_build_key=row.symbol,
        target_build_key=row.symbol.append("::ROLE::").append(row.category),
        properties=HasRoleEdge(),
    ),
    name="cellphonedb_has_role",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The intercellular_roles relation fulfils the HAS_ROLE use as the link "
                "from a molecule to a part the source flags for it: each row supplies "
                "one edge, keyed by the molecule and the role, covering every flag the "
                "graph reads.",
                limitations=(
                    Limitation(
                        "The edge carries no evidence: the source states a flag, not "
                        "the observation behind it."
                    ),
                ),
            ),
            claims=(Claim("One role row produces one HAS_ROLE edge."),),
        ),
    ),
)
