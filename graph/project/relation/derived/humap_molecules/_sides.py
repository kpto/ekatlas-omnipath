"""Project each predicted-complex member row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.derived.humap_members.relation import HumapMembers


members = HumapMembers.row_source()


class HumapComplexSideRows(Stage(members)):
    options = StageOptions(
        name="humap_complex_side_rows",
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
        value_expression("HUMAP:").append(members.shape.complex_key),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HUMAP"), meaning=Omitted)


class HumapMemberSideRows(Stage(members)):
    options = StageOptions(
        name="humap_member_side_rows",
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
