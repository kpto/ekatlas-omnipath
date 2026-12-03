"""The subunits each predicted complex lists, one row per subunit."""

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

from project.relation.derived.havugimana_members._expand import (
    HavugimanaSubunitRows,
)


subunit_rows = HavugimanaSubunitRows.row_source()


class HavugimanaMembers(DerivedRelation(subunit_rows)):
    options = DerivedRelationOptions(
        name="havugimana_members",
        contract=Contract(
            definition=Definition(
                grain="one row per complex and listed subunit",
                identity=("complex_key", "member_accession"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the subunits each predicted complex lists, one row per "
                    "subunit, so a consumer can follow a complex to its members.",
                    limitations=(
                        Limitation(
                            "A complex that lists no subunit accession contributes no "
                            "row, and the row carries no stoichiometry."
                        ),
                        Limitation(
                            "The source states the list with no membership order, so "
                            "the rows are unordered."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one subunit entry of one complex's list."),
                ),
            ),
        ),
    )

    complex_key = computed_field(
        subunit_rows.shape.complex_key,
        definition=FieldDefinition("The complex's own identifier."),
        meaning=Omitted,
    )
    member_accession = computed_field(
        subunit_rows.shape.member_accession,
        definition=FieldDefinition(
            "The subunit's accession as the source lists it."
        ),
        meaning=Omitted,
    )
