"""The carrier-substrate rows, as the workbook states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.slc import Slc


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class SlcSubstrateRows(SourceRelation[Slc]):
    options = SourceRelationOptions(
        name="slc_substrate_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per carrier and substrate term",
                identity=("hgnc_symbol", "chebi_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the carrier-substrate rows the workbook states, one row per "
                    "carrier and substrate term.",
                    limitations=(
                        Limitation(
                            "The row states the carrier by several identifiers; the "
                            "graph keeps the gene symbol and the substrate term."
                        ),
                    ),
                ),
            ),
        ),
    )

    entrez_id: Field[str] = field(
        name="entrez_id",
        definition=_text("The carrier's gene identifier.", "The row states none."),
        meaning=Omitted,
    )
    ensembl_id: Field[str] = field(
        name="ensembl_id",
        definition=_text("The carrier's genome identifier.", "The row states none."),
        meaning=Omitted,
    )
    hgnc_symbol: Field[str] = field(
        name="hgnc_symbol",
        definition=_text("The carrier's gene symbol.", "The row states none."),
        meaning=Omitted,
    )
    chebi_term: Field[str] = field(
        name="chebi_term",
        definition=_text("The substrate term's name.", "The row states none."),
        meaning=Omitted,
    )
    chebi_id: Field[str] = field(
        name="chebi_id",
        definition=_text("The substrate term's identifier.", "The row states none."),
        meaning=Omitted,
    )
    chebi_subontology: Field[str] = field(
        name="chebi_subontology",
        definition=_text(
            "The subontology the term belongs to.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
