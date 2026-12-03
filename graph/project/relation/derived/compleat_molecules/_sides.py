"""Project each predicted-complex member row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.derived.compleat_members.relation import CompleatMembers


members = CompleatMembers.row_source()


class CompleatComplexSideRows(Stage(members)):
    options = StageOptions(
        name="compleat_complex_side_rows",
        definition=Definition(
            grain="one row per complex and listed gene, naming the complex",
            identity=("complex_key", "member_accession"),
        ),
    )

    complex_key = computed_field(members.shape.complex_key, meaning=Omitted)
    member_accession = computed_field(
        members.shape.member_accession, meaning=Omitted
    )
    symbol = computed_field(
        value_expression("COMPLEAT:").append(members.shape.complex_key),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("COMPLEAT"), meaning=Omitted)


class CompleatMemberSideRows(Stage(members)):
    options = StageOptions(
        name="compleat_member_side_rows",
        definition=Definition(
            grain="one row per complex and listed gene, naming the gene",
            identity=("complex_key", "member_accession"),
        ),
    )

    complex_key = computed_field(members.shape.complex_key, meaning=Omitted)
    member_accession = computed_field(
        members.shape.member_accession, meaning=Omitted
    )
    symbol = computed_field(
        value_expression("ENTREZ:").append(members.shape.member_accession),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("ENTREZ"), meaning=Omitted)
