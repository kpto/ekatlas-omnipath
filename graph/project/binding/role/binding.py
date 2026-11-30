"""Bind the role rows to the intercellular role record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.role.node import IntercellularRoleNode
from project.relation.derived.intercellular_roles.relation import (
    IntercellularRoles,
)


roles = IntercellularRoles.row_source()


role_binding = node_binding(
    target=IntercellularRoleNode,
    rows=roles,
    bind=lambda row: NodeValues(
        build_key=row.symbol.append("::ROLE::").append(row.category),
        properties=IntercellularRoleNode(
            category=row.category,
            aspect=row.aspect,
            inferred=row.inferred,
        ),
    ),
    name="cellphonedb_role",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The intercellular_roles relation fulfils the role use as one part a "
                "molecule plays: each row supplies one record, keyed by the molecule "
                "and the role the source flags, covering every flag the graph reads.",
                limitations=(
                    Limitation(
                        "The record carries the graph's reading of the flag's aspect, "
                        "which is not the source's own statement."
                    ),
                ),
            ),
            claims=(Claim("One role row yields one role record."),),
        ),
    ),
)
