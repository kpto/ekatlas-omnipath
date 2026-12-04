"""The protein and chemical pairs with the protein resolved onto a gene symbol."""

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
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.relation.derived.ensp_symbols.relation import EnsemblProteinSymbols
from project.relation.source.stitch.actions import StitchActions


actions = StitchActions.row_source()

joined = actions.join(
    EnsemblProteinSymbols.row_source(),
    on=lambda action, symbol: (
        action.protein_id.default_to("").after_separator("."),
        symbol.ensp,
    ),
    how="inner",
)


class StitchPairs(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="stitch_pairs",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per protein and chemical binding whose protein resolves "
                    "to a gene symbol"
                ),
                identity=("symbol", "chemical"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein and chemical bindings with the protein resolved "
                    "onto a gene symbol, so a consumer can follow a gene to the "
                    "chemicals a resource records its product binding.",
                    limitations=(
                        Limitation(
                            "A pair is present only where the protein resolves through "
                            "the authority's identifier table, so the count is smaller "
                            "than the resource's own pair count."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one binding and the gene symbol its protein "
                        "resolves to."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        joined.shape.right.extract(lambda symbol: symbol.symbol),
        definition=FieldDefinition("The protein's gene symbol, with its system."),
        meaning=Omitted,
    )
    chemical = computed_field(
        regex_capture(
            joined.shape.left.extract(
                lambda action: action.chemical_id
            ).alter_rows().drop_null(),
            value_expression("^CIDm0*([0-9]+)$"),
        ),
        definition=FieldDefinition(
            "The chemical's identifier in the compound system.",
            null_meaning="The row states no compound identifier.",
        ),
        meaning=Omitted,
    )
