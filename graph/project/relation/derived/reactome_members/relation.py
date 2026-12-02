"""The proteins each pathway lists, one row per protein."""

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

from project.relation.derived.reactome_members._stage import ReactomeMemberKeys


members = ReactomeMemberKeys.row_source()


class ReactomeMembers(DerivedRelation(members)):
    options = DerivedRelationOptions(
        name="reactome_members",
        contract=Contract(
            definition=Definition(
                grain="one row per pathway and listed protein",
                identity=("pathway_key", "member"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins each pathway lists, one row per member, so a "
                    "consumer can follow a pathway to its members and a protein to the "
                    "pathways that place it.",
                    limitations=(
                        Limitation(
                            "The mapping states membership only: no reaction, order "
                            "or direction."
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
            "The pathway's name.", null_meaning="The file states no name."
        ),
        meaning=Omitted,
    )
    member = computed_field(
        members.shape.member,
        definition=FieldDefinition("The listed protein's accession."),
        meaning=Omitted,
    )
