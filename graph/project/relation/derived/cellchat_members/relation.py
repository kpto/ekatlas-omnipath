"""The pairs the resource states, with a complex side read as its members."""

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

from project.relation.derived.cellchat_members._expand import (
    LigandMemberRows,
    ReceptorMemberRows,
)


# Each expansion publishes the same three fields with the same types, so their
# rows stack; the cast states that one shared read contract.
sides = LigandMemberRows.row_source().union(
    cast(RowSource[LigandMemberRows], ReceptorMemberRows.row_source())
)

# A member that is not a gene symbol is read as absent, and a row whose other
# side is not a symbol supplies no pair.
rows = sides.where(
    lambda row: row.left_symbol.equals("")
    .not_()
    .and_(row.right_symbol.equals("").not_())
)


class CellChatMembers(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="cellchat_members",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction, ligand member and receptor member",
                identity=("interaction_name", "left_symbol", "right_symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the human, zebrafish and mouse pairs the resource states "
                    "with a complex side read as its members, so a consumer can follow "
                    "a ligand to a receptor the resource places with it, whether the "
                    "resource names one molecule or a complex of them.",
                    limitations=(
                        Limitation(
                            "The resource writes a complex as its members joined by an "
                            "underscore; the resource states that the complex takes "
                            "part, and the graph states the pair against each member, "
                            "which is a weaker claim than the resource's."
                        ),
                        Limitation(
                            "A member token that is not a gene symbol contributes no "
                            "row, so a complex the resource names with reagent names "
                            "is absent."
                        ),
                        Limitation(
                            "The resource writes a non-human symbol in lower case; the "
                            "graph raises it to the upper case it keys molecules by, so "
                            "a non-human symbol whose case does not match its human "
                            "counterpart stays its own key."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one ligand member and one receptor member of one "
                        "interaction the resource states."
                    ),
                ),
            ),
        ),
    )

    interaction_name = computed_field(
        rows.shape.pair_key,
        definition=FieldDefinition(
            "The interaction's name as the resource writes it."
        ),
        meaning=Omitted,
    )
    left_symbol = computed_field(
        rows.shape.left_symbol,
        definition=FieldDefinition("The ligand member's gene symbol."),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        rows.shape.right_symbol,
        definition=FieldDefinition("The receptor member's gene symbol."),
        meaning=Omitted,
    )
