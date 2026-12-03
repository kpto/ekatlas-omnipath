"""The factor to microRNA regulations the network states, one row per pair."""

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
    value_expression,
)
from ekatlas.distribution.languages.data import RowSource

from project.relation.derived.encode_regulations._stage import (
    EncodeForwardRows,
    EncodeReverseRows,
)


# The line's tag states which endpoint is written first; the two stages name the
# factor and the microRNA in each order, and their rows stack under one shape.
links = EncodeForwardRows.row_source().union(
    cast(RowSource[EncodeForwardRows], EncodeReverseRows.row_source())
)


class EncodePairKey(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    sign: Selection[str]


pairs = links.group_by(
    keys=EncodePairKey,
    by=lambda row: {
        "left_key": row.left_key,
        "right_key": row.right_key,
        "sign": value_expression("unstated"),
    },
)

pair_key = pairs.shape.by


class EncodeRegulations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="encode_regulations",
        contract=Contract(
            definition=Definition(
                grain="one row per transcription factor and microRNA the network states",
                identity=("left_key", "right_key", "sign"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the factor to microRNA regulations the network states, keyed "
                    "by the factor's symbol and the microRNA's name, so a consumer can "
                    "follow what a factor targets.",
                    limitations=(
                        Limitation(
                            "The network states the pair and no direction of effect, so "
                            "the sign is unstated."
                        ),
                        Limitation(
                            "The microRNA is keyed by the name this network writes, so "
                            "another resource that spells the same microRNA differently "
                            "supplies a separate molecule."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one transcription factor and microRNA the network "
                        "states as related."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        pair_key.extract(lambda key: key.left_key),
        definition=FieldDefinition(
            "The transcription factor's gene symbol, with its system."
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        pair_key.extract(lambda key: key.right_key),
        definition=FieldDefinition("The microRNA's name, with the naming system."),
        meaning=Omitted,
    )
    sign = computed_field(
        pair_key.extract(lambda key: key.sign),
        definition=FieldDefinition("The direction of effect, unstated by the network."),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("ENCODE"),
        definition=FieldDefinition("The network that states the regulation."),
        meaning=Omitted,
    )
