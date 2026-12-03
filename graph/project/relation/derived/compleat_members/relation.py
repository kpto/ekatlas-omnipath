"""The genes each predicted complex lists, one row per gene."""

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
    all_of,
    computed_field,
)

from project.relation.derived.compleat_members._expand import (
    CompleatSubunitRows,
)


rows = CompleatSubunitRows.row_source().where(
    lambda row: all_of(
        row.complex_key.equals("").not_(),
        row.member_accession.equals("").not_(),
    )
)


class CompleatMembers(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="compleat_members",
        contract=Contract(
            definition=Definition(
                grain="one row per complex and listed gene",
                identity=("complex_key", "member_accession"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes each predicted complex lists, one row per gene, so a "
                    "consumer can follow a complex to its members.",
                    limitations=(
                        Limitation(
                            "A complex that lists no gene contributes no row, and the "
                            "row carries no stoichiometry."
                        ),
                        Limitation(
                            "The source states the list with no membership order, so "
                            "the rows are unordered."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one gene entry of one complex's list."),
                ),
            ),
        ),
    )

    complex_key = computed_field(
        rows.shape.complex_key,
        definition=FieldDefinition("The complex's own identifier."),
        meaning=Omitted,
    )
    complex_name = computed_field(
        rows.shape.complex_name,
        definition=FieldDefinition(
            "The name the source states for the complex.",
            null_meaning="The source states no name.",
        ),
        meaning=Omitted,
    )
    member_accession = computed_field(
        rows.shape.member_accession,
        definition=FieldDefinition(
            "The gene's identifier as the source lists it."
        ),
        meaning=Omitted,
    )
