"""The scored pairs with the first protein resolved to a symbol."""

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
from project.relation.source.string.physical import StringPhysical


pairs = StringPhysical.row_source()

joined = pairs.join(
    EnsemblProteinSymbols.row_source(),
    on=lambda pair, symbol: (
        pair.protein_a.default_to("").after_separator("."),
        symbol.ensp,
    ),
    how="inner",
)


class StringLeftMapped(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="string_left_mapped",
        contract=Contract(
            definition=Definition(
                grain="one row per scored pair whose first protein resolves to a symbol",
                identity=("protein_a", "protein_b", "left_symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the scored pairs with the first protein resolved onto its gene "
                    "symbol, so the second side can be resolved in the same way.",
                    limitations=(
                        Limitation(
                            "A pair whose first protein the identity map does not resolve "
                            "is absent here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one scored pair and the symbol the first protein "
                        "resolves to."
                    ),
                ),
            ),
        ),
    )

    protein_a = computed_field(
        joined.shape.left.extract(lambda pair: pair.protein_a),
        definition=FieldDefinition("The pair's first protein identifier as stated."),
        meaning=Omitted,
    )
    protein_b = computed_field(
        joined.shape.left.extract(lambda pair: pair.protein_b),
        definition=FieldDefinition("The pair's second protein identifier as stated."),
        meaning=Omitted,
    )
    left_symbol = computed_field(
        joined.shape.right.extract(lambda symbol: symbol.symbol),
        definition=FieldDefinition("The first protein's gene symbol, with its system."),
        meaning=Omitted,
    )
