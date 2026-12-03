"""The network's directed links, keyed by the gene names its node table gives."""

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

from project.relation.derived.wang_regulations._stage import WangSecondRows


links = WangSecondRows.row_source()


class WangLinkKey(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    sign: Selection[str]


# The network states its sign as a marker: '+' acts, '-' restrains and '0'
# states no direction; the graph reads each as the word it denotes. A pair the
# network states at two signs is two rows, one per sign.
pairs = links.group_by(
    keys=WangLinkKey,
    by=lambda row: {
        "left_key": row.left_symbol,
        "right_key": row.right_symbol,
        "sign": row.link_type.default_to("")
        .replace("+", "activation")
        .replace("-", "repression")
        .replace("0", "unstated"),
    },
)

pair_key = pairs.shape.by


class WangRegulations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="wang_regulations",
        contract=Contract(
            definition=Definition(
                grain="one row per pair of molecules and sign the network states",
                identity=("left_key", "right_key", "sign"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the directed links the network states, keyed by the gene "
                    "names its node table gives, so a consumer can follow what the "
                    "network says a molecule acts on and which way.",
                    limitations=(
                        Limitation(
                            "The network states a link by two of its own node numbers; "
                            "a link whose number the node table does not name is "
                            "absent rather than guessed."
                        ),
                        Limitation(
                            "The sign is the network's marker read as a word; the "
                            "network states no mechanism, cell or condition for it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one directed link the network states, naming the "
                        "molecule it runs from, the molecule it runs to and its sign."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        pair_key.extract(lambda key: key.left_key),
        definition=FieldDefinition(
            "The gene name of the molecule the link runs from, with its system."
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        pair_key.extract(lambda key: key.right_key),
        definition=FieldDefinition(
            "The gene name of the molecule the link runs to, with its system."
        ),
        meaning=Omitted,
    )
    sign = computed_field(
        pair_key.extract(lambda key: key.sign),
        definition=FieldDefinition(
            "The direction the network states: activation, repression or unstated.",
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("WangLab"),
        definition=FieldDefinition("The network that states the link."),
        meaning=Omitted,
    )
