"""The scored pairs with both proteins resolved onto gene symbols."""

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

from project.relation.derived.ensp_symbols.relation import EnsemblProteinSymbols
from project.relation.derived.string_left_mapped.relation import StringLeftMapped


pairs = StringLeftMapped.row_source()

joined = pairs.join(
    EnsemblProteinSymbols.row_source(),
    on=lambda pair, symbol: (
        pair.protein_b.default_to("").after_separator("."),
        symbol.ensp,
    ),
    how="inner",
)


class StringPairs(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="string_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per scored pair whose two proteins resolve to gene symbols",
                identity=("left_key", "right_key"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the scored pairs with both proteins resolved onto gene "
                    "symbols, so the consensus can count the resource in the same key "
                    "system as the curated interaction sources.",
                    limitations=(
                        Limitation(
                            "A pair is present only where both proteins resolve through "
                            "the identifier table and the identity map, so the count is "
                            "smaller than the resource's own pair count."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one scored pair and the two gene symbols its "
                        "proteins resolve to."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        joined.shape.left.extract(lambda pair: pair.left_symbol),
        definition=FieldDefinition("The first protein's gene symbol, with its system."),
        meaning=Omitted,
    )
    right_key = computed_field(
        joined.shape.right.extract(lambda symbol: symbol.symbol),
        definition=FieldDefinition("The second protein's gene symbol, with its system."),
        meaning=Omitted,
    )
