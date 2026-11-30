"""The subunits each complex lists, one row per subunit."""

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

from project.relation.derived.complex_members._expand import ComplexSubunitRows


subunit_rows = ComplexSubunitRows.row_source()


class ComplexMembers(DerivedRelation(subunit_rows)):
    options = DerivedRelationOptions(
        name="complex_members",
        contract=Contract(
            definition=Definition(
                grain="one row per complex and listed subunit",
                identity=("complex_key", "member_accession"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the subunits each complex lists, one row per subunit, so a "
                    "consumer can follow a complex to its members.",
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
    complex_name = computed_field(
        subunit_rows.shape.complex_name,
        definition=FieldDefinition(
            "The name the source states for the complex.",
            null_meaning="The source states no name.",
        ),
        meaning=Omitted,
    )
    reference = computed_field(
        subunit_rows.shape.reference,
        definition=FieldDefinition(
            "The reference the source states for the complex.",
            null_meaning="The source gives no reference.",
        ),
        meaning=Omitted,
    )
