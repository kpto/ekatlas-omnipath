"""The genes each gene set lists, one row per member."""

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

from project.relation.derived.msigdb_members._expand import (
    MsigdbBiocartaMemberRows,
    MsigdbC1MemberRows,
    MsigdbCgnMemberRows,
    MsigdbCgpMemberRows,
    MsigdbGoBpMemberRows,
    MsigdbGoCcMemberRows,
    MsigdbGoMfMemberRows,
    MsigdbHpoMemberRows,
    MsigdbImmuneMemberRows,
    MsigdbKeggMemberRows,
    MsigdbMemberRows,
    MsigdbPidMemberRows,
    MsigdbHallmarkMemberRows,
    MsigdbWikipathwaysMemberRows,
    MsigdbC6MemberRows,
    MsigdbReactomeMemberRows,
    MsigdbTftMemberRows,
)


# The collection files' stages publish the same fields with the same types, so
# their rows stack; the cast states that shared read contract.
members = (
    MsigdbMemberRows.row_source()
    .union(cast(RowSource[MsigdbMemberRows], MsigdbGoBpMemberRows.row_source()))
    .union(cast(RowSource[MsigdbMemberRows], MsigdbKeggMemberRows.row_source()))
    .union(
        cast(RowSource[MsigdbMemberRows], MsigdbReactomeMemberRows.row_source())
    )
    .union(cast(RowSource[MsigdbMemberRows], MsigdbImmuneMemberRows.row_source()))
    .union(cast(RowSource[MsigdbMemberRows], MsigdbGoMfMemberRows.row_source()))
    .union(cast(RowSource[MsigdbMemberRows], MsigdbHpoMemberRows.row_source()))
    .union(cast(RowSource[MsigdbMemberRows], MsigdbGoCcMemberRows.row_source()))
    .union(cast(RowSource[MsigdbMemberRows], MsigdbC1MemberRows.row_source()))
    .union(
        cast(RowSource[MsigdbMemberRows], MsigdbBiocartaMemberRows.row_source())
    )
    .union(cast(RowSource[MsigdbMemberRows], MsigdbTftMemberRows.row_source()))
    .union(cast(RowSource[MsigdbMemberRows], MsigdbCgpMemberRows.row_source()))
    .union(cast(RowSource[MsigdbMemberRows], MsigdbCgnMemberRows.row_source()))
    .union(cast(RowSource[MsigdbMemberRows], MsigdbPidMemberRows.row_source()))
    .union(
        cast(RowSource[MsigdbMemberRows], MsigdbHallmarkMemberRows.row_source())
    )
    .union(
        cast(
            RowSource[MsigdbMemberRows], MsigdbWikipathwaysMemberRows.row_source()
        )
    )
    .union(cast(RowSource[MsigdbMemberRows], MsigdbC6MemberRows.row_source()))
)


class MsigdbMembers(DerivedRelation(members)):
    options = DerivedRelationOptions(
        name="msigdb_members",
        contract=Contract(
            definition=Definition(
                grain="one row per set and listed gene",
                identity=("pathway_key", "member"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes each gene set lists, one row per member, so a "
                    "consumer can follow a set to its genes and a gene to the sets that "
                    "place it.",
                    limitations=(
                        Limitation(
                            "The list states membership only: no reaction, order or "
                            "direction."
                        ),
                        Limitation(
                            "A gene appears once for every set that lists it."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one gene one set lists."),
                ),
            ),
        ),
    )

    pathway_key = computed_field(
        members.shape.pathway_key,
        definition=FieldDefinition("The set's identifier, with its system."),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        members.shape.pathway_name,
        definition=FieldDefinition(
            "The set's name as the file states it.",
            null_meaning="The file states no name.",
        ),
        meaning=Omitted,
    )
    member = computed_field(
        members.shape.member,
        definition=FieldDefinition(
            "The gene's symbol as the file lists it.",
            null_meaning="The list states no symbol.",
        ),
        meaning=Omitted,
    )
