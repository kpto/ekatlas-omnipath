"""The proteins each KEGG pathway lists, one row per member."""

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

from project.relation.derived.kegg_members._expand import KeggMemberRows


members = KeggMemberRows.row_source()


class KeggMembers(DerivedRelation(members)):
    options = DerivedRelationOptions(
        name="kegg_members",
        contract=Contract(
            definition=Definition(
                grain="one row per pathway and listed protein",
                identity=("pathway_key", "member"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins each KEGG pathway lists, one row per member, so "
                    "a consumer can follow a pathway to its members and a protein to "
                    "the pathways that place it.",
                    limitations=(
                        Limitation(
                            "The list states membership only: no reaction, order or "
                            "direction."
                        ),
                        Limitation(
                            "A protein appears once for every pathway that lists it."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one protein one pathway lists."),
                ),
            ),
        ),
    )

    pathway_key = computed_field(
        members.shape.pathway_key,
        definition=FieldDefinition("The pathway's identifier, with its system."),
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
            "The protein's accession as the file lists it.",
            null_meaning="The list states no accession.",
        ),
        meaning=Omitted,
    )
