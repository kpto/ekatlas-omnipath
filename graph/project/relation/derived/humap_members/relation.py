"""The subunits each predicted complex lists, one row per subunit."""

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
)
from ekatlas.distribution.languages.data import RowSource

from project.relation.derived.humap_members._expand import (
    Humap2SubunitRows,
    Humap3SubunitRows,
)


# The two releases' subunit rows publish the same fields with the same types, so
# their rows stack; the cast states that shared read contract.
subunit_rows = Humap2SubunitRows.row_source().union(
    cast(RowSource[Humap2SubunitRows], Humap3SubunitRows.row_source())
)


class HumapMembers(DerivedRelation(subunit_rows)):
    options = DerivedRelationOptions(
        name="humap_members",
        contract=Contract(
            definition=Definition(
                grain="one row per complex and listed subunit",
                identity=("complex_key", "member_accession"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the subunits each predicted complex lists across the "
                    "resource's releases, one row per subunit, so a consumer can follow "
                    "a complex to its members.",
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
