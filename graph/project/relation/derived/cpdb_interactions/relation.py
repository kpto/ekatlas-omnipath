"""The binary interactions the aggregation resource lists, one row each."""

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

from project.relation.source.cpdb.pairs import CpdbPairs


# A binary interaction is a line whose gene-name list names exactly two
# participants: a first member, a remainder, and no member after the remainder.
rows = CpdbPairs.row_source().where(
    lambda row: all_of(
        row.genenames.default_to("").before_separator(",").equals("").not_(),
        row.genenames.default_to("").after_separator(",").equals("").not_(),
        row.genenames.default_to("")
        .after_separator(",")
        .after_separator(",")
        .equals(""),
    )
)


class CpdbPairKey(Shape):
    symbol_a: Selection[str]
    symbol_b: Selection[str]
    reference: Selection[str]


# The same pair may be restated on several lines; the graph keeps one row per
# pair and first reference.
pairs = rows.group_by(
    keys=CpdbPairKey,
    by=lambda row: {
        "symbol_a": row.genenames.default_to("").before_separator(","),
        "symbol_b": row.genenames.default_to("")
        .after_separator(",")
        .before_separator(","),
        "reference": row.publications.default_to("").before_separator(","),
    },
)

pair_key = pairs.shape.by


class CpdbInteractions(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="cpdb_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per pair of gene names and first reference",
                identity=("symbol_a", "symbol_b", "reference"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the binary interactions the resource lists, keyed by the "
                    "gene names their participants carry, so a consumer can follow "
                    "what a molecule physically interacts with.",
                    limitations=(
                        Limitation(
                            "An interaction that lists a number of participants other "
                            "than two is not read, because it states a group and not a "
                            "pair."
                        ),
                        Limitation(
                            "The gene names are keyed in the human gene system as the "
                            "resource states them, and the resource aggregates other "
                            "databases, so a pair may already be stated by one of them."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one binary interaction the resource lists, with "
                        "the first reference it states."
                    ),
                ),
            ),
        ),
    )

    symbol_a = computed_field(
        value_expression("HGNC:").append(pair_key.extract(lambda key: key.symbol_a)),
        definition=FieldDefinition("The first participant's gene name with its system."),
        meaning=Omitted,
    )
    symbol_b = computed_field(
        value_expression("HGNC:").append(pair_key.extract(lambda key: key.symbol_b)),
        definition=FieldDefinition("The second participant's gene name with its system."),
        meaning=Omitted,
    )
    reference = computed_field(
        pair_key.extract(lambda key: key.reference),
        definition=FieldDefinition(
            "The first publication the resource lists, or empty.",
            null_meaning="The resource lists no publication.",
        ),
        meaning=Omitted,
    )
