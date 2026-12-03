"""The map's directed relations, keyed by the partners' human accessions."""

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
    all_of,
    computed_field,
    value_expression,
)

from project.relation.source.ca1.interactions import Ca1InteractionRows


# A relation whose human accession the map leaves blank cannot name a molecule,
# so the read keeps the rows that state both.
rows = Ca1InteractionRows.row_source().where(
    lambda row: all_of(
        row.source_human.default_to("").equals("").not_(),
        row.source_human.default_to("").equals("NA").not_(),
        row.target_human.default_to("").equals("").not_(),
        row.target_human.default_to("").equals("NA").not_(),
    )
)


class Ca1Key(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    sign: Selection[str]


# The map states its effect as a marker: '+' acts, '-' restrains and a blank or
# zero states none; the graph reads each as the word it denotes.
pairs = rows.group_by(
    keys=Ca1Key,
    by=lambda row: {
        "left_key": value_expression("UNIPROT:")
        .append(row.source_human.alter_rows().drop_null()),
        "right_key": value_expression("UNIPROT:")
        .append(row.target_human.alter_rows().drop_null()),
        "sign": row.effects.default_to("")
        .replace("+", "activation")
        .replace("-", "repression")
        .replace("_", "unstated")
        .replace("0", "unstated"),
    },
)

pair_key = pairs.shape.by


class Ca1Regulations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="ca1_regulations",
        contract=Contract(
            definition=Definition(
                grain="one row per pair of human accessions and sign",
                identity=("left_key", "right_key", "sign"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the directed relations the map states, keyed by the two "
                    "partners' human accessions, so a consumer can follow what the map "
                    "says acts on what.",
                    limitations=(
                        Limitation(
                            "The map states one relation per citation and kind; the graph "
                            "reads the pair and the effect and leaves the citation."
                        ),
                        Limitation(
                            "The sign is the map's marker read as a word; the map states "
                            "no mechanism, cell or condition for it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one pair and sign the map states."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        pair_key.extract(lambda key: key.left_key),
        definition=FieldDefinition("The first partner's accession with its system."),
        meaning=Omitted,
    )
    right_key = computed_field(
        pair_key.extract(lambda key: key.right_key),
        definition=FieldDefinition("The second partner's accession with its system."),
        meaning=Omitted,
    )
    sign = computed_field(
        pair_key.extract(lambda key: key.sign),
        definition=FieldDefinition(
            "The direction the map states: activation, repression or unstated.",
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("Maayan 2005"),
        definition=FieldDefinition("The map that states the relation."),
        meaning=Omitted,
    )
