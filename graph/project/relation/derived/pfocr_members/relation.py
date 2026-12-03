"""The genes each pathway figure lists, one row per member."""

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

from project.relation.derived.pfocr_members._expand import PfocrMemberRows


members = PfocrMemberRows.row_source()


class PfocrMembers(DerivedRelation(members)):
    options = DerivedRelationOptions(
        name="pfocr_members",
        contract=Contract(
            definition=Definition(
                grain="one row per figure and listed gene",
                identity=("pathway_key", "member"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes each pathway figure lists, one row per member, so a "
                    "consumer can follow a figure to its genes and a gene to the "
                    "figures that place it.",
                    limitations=(
                        Limitation(
                            "The list states membership only: no reaction, order or "
                            "direction."
                        ),
                        Limitation(
                            "A gene appears once for every figure that lists it."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one gene one figure lists."),
                ),
            ),
        ),
    )

    pathway_key = computed_field(
        members.shape.pathway_key,
        definition=FieldDefinition("The figure's identifier, with its system."),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        members.shape.pathway_name,
        definition=FieldDefinition(
            "The pathway's name as the file states it.",
            null_meaning="The file states no name.",
        ),
        meaning=Omitted,
    )
    member = computed_field(
        members.shape.member,
        definition=FieldDefinition(
            "The gene's identifier as the file lists it.",
            null_meaning="The list states no identifier.",
        ),
        meaning=Omitted,
    )
