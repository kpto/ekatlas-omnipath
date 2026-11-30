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


members = ComplexMembers.row_source()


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
