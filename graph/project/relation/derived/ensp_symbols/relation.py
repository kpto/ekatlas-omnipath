"""The Ensembl protein identifiers the graph resolves onto a gene symbol."""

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

from project.relation.derived.idmap_ensp_symbols.relation import IdmapEnspSymbols


class EnsemblProteinSymbols(DerivedRelation(IdmapEnspSymbols.row_source())):
    options = DerivedRelationOptions(
        name="ensp_symbols",
        contract=Contract(
            definition=Definition(
                grain="one row per Ensembl protein identifier and the gene symbol it resolves to",
                identity=("ensp", "symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read which gene symbol an Ensembl protein identifier resolves to, so "
                    "a source keyed by Ensembl protein can be read in a gene key.",
                    limitations=(
                        Limitation(
                            "The resolution uses one authority's mapping, so a protein it "
                            "does not map is absent rather than guessed."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one Ensembl protein identifier and the symbol the "
                        "authority maps to the same accession."
                    ),
                ),
            ),
        ),
    )

    ensp = computed_field(
        IdmapEnspSymbols.row_source().shape.ensp,
        definition=FieldDefinition("The Ensembl protein identifier, without its version."),
        meaning=Omitted,
    )
    symbol = computed_field(
        IdmapEnspSymbols.row_source().shape.symbol,
        definition=FieldDefinition("The gene's symbol, with its system."),
        meaning=Omitted,
    )
