"""The chemicals each pathway figure lists, one row per member."""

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

from project.relation.derived.pfocr_chemical_members._expand import (
    PfocrChemicalMemberRows,
)


members = PfocrChemicalMemberRows.row_source()


class PfocrChemicalMembers(DerivedRelation(members)):
    options = DerivedRelationOptions(
        name="pfocr_chemical_members",
        contract=Contract(
            definition=Definition(
                grain="one row per figure and listed chemical",
                identity=("pathway_key", "member"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the chemicals each pathway figure lists, one row per member, "
                    "so a consumer can follow a figure to its chemicals and a chemical "
                    "to the figures that place it.",
                    limitations=(
                        Limitation(
                            "The list states membership only: no reaction, order or "
                            "direction."
                        ),
                        Limitation(
                            "A chemical appears once for every figure that lists it."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one chemical one figure lists."),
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
            "The chemical's identifier as the file lists it.",
            null_meaning="The list states no identifier.",
        ),
        meaning=Omitted,
    )
