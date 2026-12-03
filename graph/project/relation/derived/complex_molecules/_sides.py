"""Project each complex-member row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.derived.complex_members.relation import ComplexMembers
from project.relation.derived.complex_portal_members.relation import (
    ComplexPortalMembers,
)


members = ComplexMembers.row_source()
curated = ComplexPortalMembers.row_source()


class ComplexSideRows(Stage(members)):
    options = StageOptions(
        name="complex_side_rows",
        definition=Definition(
            grain="one row per complex and listed subunit, naming the complex",
            identity=("complex_key", "member_accession"),
        ),
    )

    complex_key = computed_field(members.shape.complex_key, meaning=Omitted)
    member_accession = computed_field(
        members.shape.member_accession, meaning=Omitted
    )
    symbol = computed_field(
        value_expression("CORUM:").append(members.shape.complex_key),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("CORUM"), meaning=Omitted)


class MemberSideRows(Stage(members)):
    options = StageOptions(
        name="member_side_rows",
        definition=Definition(
            grain="one row per complex and listed subunit, naming the subunit",
            identity=("complex_key", "member_accession"),
        ),
    )

    complex_key = computed_field(members.shape.complex_key, meaning=Omitted)
    member_accession = computed_field(
        members.shape.member_accession, meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(members.shape.member_accession),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class ComplexPortalSideRows(Stage(curated)):
    options = StageOptions(
        name="complex_portal_side_rows",
        definition=Definition(
            grain="one row per curated complex and listed molecule, naming the complex",
            identity=("complex_key", "member_accession"),
        ),
    )

    complex_key = computed_field(curated.shape.complex_key, meaning=Omitted)
    member_accession = computed_field(
        curated.shape.member_accession, meaning=Omitted
    )
    symbol = computed_field(
        value_expression("COMPLEXPORTAL:").append(curated.shape.complex_key),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("COMPLEXPORTAL"), meaning=Omitted)


class ComplexPortalMemberSideRows(Stage(curated)):
    options = StageOptions(
        name="complex_portal_member_side_rows",
        definition=Definition(
            grain="one row per curated complex and listed molecule, naming the molecule",
            identity=("complex_key", "member_accession"),
        ),
    )

    complex_key = computed_field(curated.shape.complex_key, meaning=Omitted)
    member_accession = computed_field(
        curated.shape.member_accession, meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(curated.shape.member_accession),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
