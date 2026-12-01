"""The roles the source flags for each molecule, one row each."""

from typing import cast

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
    value_expression,
)
from ekatlas.distribution.languages.data import RowSource

from project.relation.derived.intercellular_roles._roles import (
    CellCellReceptorRoleRows,
    EcmRoleRows,
    LigandRoleRows,
    ReceptorRoleRows,
    SecretedRoleRows,
    TransmembraneRoleRows,
)


# Each role stage publishes the same four fields with the same types, so their
# rows stack; the casts state that one shared read contract.
roles = (
    ReceptorRoleRows.row_source()
    .union(cast(RowSource[ReceptorRoleRows], SecretedRoleRows.row_source()))
    .union(cast(RowSource[ReceptorRoleRows], TransmembraneRoleRows.row_source()))
    .union(cast(RowSource[ReceptorRoleRows], EcmRoleRows.row_source()))
    .union(cast(RowSource[ReceptorRoleRows], LigandRoleRows.row_source()))
    .union(cast(RowSource[ReceptorRoleRows], CellCellReceptorRoleRows.row_source()))
    .distinct()
)


class IntercellularRoles(DerivedRelation(roles)):
    options = DerivedRelationOptions(
        name="intercellular_roles",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule and role a source flags",
                identity=("symbol", "category"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the roles the sources flag for a molecule, so a consumer can "
                    "follow from a molecule to the part it plays across cells.",
                    limitations=(
                        Limitation(
                            "A role is the resource's own flag; the graph states "
                            "whether the flag describes where a molecule is or what it "
                            "does, and that reading is the graph's, not the source's."
                        ),
                        Limitation(
                            "A source's remaining role flags are not read and a composite "
                            "flag contributes only the parts the graph names, so a "
                            "role they state is absent here."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one role flagged for one molecule."),
                ),
            ),
        ),
    )

    symbol = computed_field(
        roles.shape.symbol,
        definition=FieldDefinition(
            "The molecule's accession with its accession system."
        ),
        meaning=Omitted,
    )
    category = computed_field(
        roles.shape.category,
        definition=FieldDefinition("The role the source flags for the molecule."),
        meaning=Omitted,
    )
    aspect = computed_field(
        roles.shape.aspect,
        definition=FieldDefinition(
            "The graph's reading of the role: locational if the source's flag says "
            "where a molecule is, functional if it says what the molecule does."
        ),
        meaning=Omitted,
    )

    inferred = computed_field(
        value_expression(True),
        definition=FieldDefinition(
            "Whether the graph derived this row's content rather than reading it."
        ),
        meaning=Omitted,
    )
