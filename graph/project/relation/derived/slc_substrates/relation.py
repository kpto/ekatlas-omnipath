"""The carrier substrates, with each term resolved onto the vocabulary."""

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
    all_of,
    computed_field,
)

from project.relation.source.chebi.terms import ChebiTerms
from project.relation.source.slc.substrates import SlcSubstrateRows


rows = SlcSubstrateRows.row_source().where(
    lambda row: all_of(
        row.hgnc_symbol.default_to("").equals("").not_(),
        row.chebi_id.default_to("").equals("").not_(),
    )
)

# The term is resolved against the vocabulary the graph publishes, so a term the
# vocabulary does not define is left absent rather than carried as a bare string.
resolved = rows.join(
    ChebiTerms.row_source(),
    on=lambda row, term: (row.chebi_id, term.term_id),
    how="left",
)


class SlcSubstrates(DerivedRelation(resolved)):
    options = DerivedRelationOptions(
        name="slc_substrates",
        contract=Contract(
            definition=Definition(
                grain="one row per carrier and substrate term",
                identity=("hgnc_symbol", "chebi_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the substrates the resource states for each carrier, one row "
                    "per carrier and term, with the term resolved onto the vocabulary "
                    "the graph publishes, so a consumer can read what a carrier "
                    "transports.",
                    limitations=(
                        Limitation(
                            "A term the vocabulary does not define is carried with no "
                            "resolved identifier rather than as a bare string."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one carrier and one substrate term the resource "
                        "states."
                    ),
                ),
            ),
        ),
    )

    hgnc_symbol = computed_field(
        resolved.shape.left.extract(lambda row: row.hgnc_symbol),
        definition=FieldDefinition("The carrier's gene symbol."),
        meaning=Omitted,
    )
    chebi_term = computed_field(
        resolved.shape.left.extract(lambda row: row.chebi_term),
        definition=FieldDefinition(
            "The substrate term's name as the resource writes it.",
            null_meaning="The row states no name.",
        ),
        meaning=Omitted,
    )
    chebi_id = computed_field(
        resolved.shape.left.extract(lambda row: row.chebi_id),
        definition=FieldDefinition("The substrate term's identifier as the resource writes it."),
        meaning=Omitted,
    )
    chebi_term_id = computed_field(
        resolved.shape.right.extract(lambda term: term.term_id),
        definition=FieldDefinition(
            "The term's identifier where the vocabulary publishes it.",
            null_meaning="The vocabulary does not define the term the row states.",
        ),
        meaning=Omitted,
    )
