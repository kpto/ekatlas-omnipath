"""The molecules the role flags name, one row each."""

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
)

from project.relation.derived.role_molecules._members import RoleMemberRows


member_rows = RoleMemberRows.row_source().distinct()


class RoleMolecules(DerivedRelation(member_rows)):
    options = DerivedRelationOptions(
        name="role_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule flagged for at least one role",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the molecules the role flags name, one row each, so a "
                    "consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "A molecule appears once however many roles it is flagged "
                            "for."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one molecule flagged for at least one role."),
                ),
            ),
        ),
    )

    symbol = computed_field(
        member_rows.shape.symbol,
        definition=FieldDefinition(
            "The molecule's accession with its accession system."
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        member_rows.shape.namespace,
        definition=FieldDefinition(
            "The accession system the molecule's accession belongs to."
        ),
        meaning=Omitted,
    )
