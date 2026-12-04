"""The interactions the resource states, with a multi-molecule side read apart."""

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

from project.relation.derived.neuronchat_members._expand import (
    LigandContributorRows,
    ReceptorSubunitRows,
)


# Each expansion publishes the same three fields with the same types, so their
# rows stack; the cast states that one shared read contract.
sides = LigandContributorRows.row_source().union(
    cast(RowSource[LigandContributorRows], ReceptorSubunitRows.row_source())
)

# A token that is not a gene symbol is read as absent, and a row whose other side
# is not a symbol supplies no pair.
rows = sides.where(
    lambda row: row.left_symbol.equals("")
    .not_()
    .and_(row.right_symbol.equals("").not_())
)


class NeuronChatMembers(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="neuronchat_members",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction, ligand contributor and receptor subunit",
                identity=("interaction_name", "left_symbol", "right_symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interactions the resource states with a multi-molecule "
                    "side read apart, so a consumer can follow a ligand contributor to "
                    "the receptor subunit the resource places with it.",
                    limitations=(
                        Limitation(
                            "The resource states several molecules that contribute a "
                            "ligand, such as the enzymes that produce a "
                            "neurotransmitter; the graph states the pair against each "
                            "contributor, which is a weaker claim than the resource's."
                        ),
                        Limitation(
                            "A ligand contributor or receptor token that is not a gene "
                            "symbol contributes no row."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one ligand contributor and one receptor subunit of "
                        "one interaction the resource states."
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
        definition=FieldDefinition(
            "The gene symbol of the molecule that contributes the ligand."
        ),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        rows.shape.right_symbol,
        definition=FieldDefinition("The gene symbol of the receptor subunit."),
        meaning=Omitted,
    )
