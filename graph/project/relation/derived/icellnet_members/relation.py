"""The pairs the resource states, with a multi-subunit side read as its members."""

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
    Selection,
    Shape,
    computed_field,
)
from ekatlas.distribution.languages.data import RowSource

from project.relation.derived.icellnet_members._expand import (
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
    lambda row: row.left_symbol.equals("").not_().and_(
        row.right_symbol.equals("").not_()
    )
)


class IcellnetPairKey(Shape):
    left_symbol: Selection[str]
    right_symbol: Selection[str]
    reference: Selection[str]


# A pair may be stated by both expansions and by several rows; the graph keeps
# one row per ligand member, receptor member and reference.
pairs = rows.group_by(
    keys=IcellnetPairKey,
    by=lambda row: {
        "left_symbol": row.left_symbol,
        "right_symbol": row.right_symbol,
        "reference": row.reference,
    },
)

pair_key = pairs.shape.by


class IcellnetMembers(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="icellnet_members",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand member, receptor member and reference",
                identity=("left_symbol", "right_symbol", "reference"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pairs the resource states with a multi-subunit side read "
                    "as its members, so a consumer can follow a ligand to a receptor "
                    "the resource places with it, whether the resource names one "
                    "molecule or several on a side.",
                    limitations=(
                        Limitation(
                            "The resource states that a side of several subunits takes "
                            "part as a group; the graph states the pair against each "
                            "member, which is a weaker claim than the resource's."
                        ),
                        Limitation(
                            "A pair whose two sides are both multi-subunit is not read, "
                            "because the two expansions each require the other side to "
                            "be a single molecule."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one ligand subunit and one receptor subunit of one "
                        "pair the resource states."
                    ),
                ),
            ),
        ),
    )

    left_symbol = computed_field(
        pair_key.extract(lambda key: key.left_symbol),
        definition=FieldDefinition("The ligand member's gene symbol."),
        meaning=Omitted,
    )
    right_symbol = computed_field(
        pair_key.extract(lambda key: key.right_symbol),
        definition=FieldDefinition("The receptor member's gene symbol."),
        meaning=Omitted,
    )
    reference = computed_field(
        pair_key.extract(lambda key: key.reference),
        definition=FieldDefinition(
            "The publication identifier the resource cites, or empty.",
            null_meaning="The resource cites no reference.",
        ),
        meaning=Omitted,
    )
