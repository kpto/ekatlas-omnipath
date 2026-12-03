"""The enzyme-substrate rows, as the workbook states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.phosphatome import Phosphatome


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PhosphatomeSubstrateRows(SourceRelation[Phosphatome]):
    options = SourceRelationOptions(
        name="phosphatome_substrate_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per enzyme and substrate the workbook states",
                identity=(
                    "enzyme_gene_symbol",
                    "enzyme_type",
                    "substrate_gene_symbol",
                    "substrate_residue_amino_acid_type_position",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the enzyme-substrate relations the workbook states, one row "
                    "per relation with the enzyme, its type, the substrate's accession "
                    "and residue and the evidence.",
                    limitations=(
                        Limitation(
                            "A partner the workbook states without a gene symbol is "
                            "carried as it writes it and not read by the relation."
                        ),
                    ),
                ),
            ),
        ),
    )

    enzyme_gene_symbol: Field[str] = field(
        definition=_text(
            "The enzyme's gene symbol.",
            "The row states no enzyme symbol.",
        ),
        meaning=Omitted,
    )
    enzyme_type: Field[str] = field(
        definition=_text(
            "The enzyme's type, a kinase or a phosphatase.",
            "The row states no enzyme type.",
        ),
        meaning=Omitted,
    )
    substrate_gene_symbol: Field[str] = field(
        definition=_text(
            "The substrate's gene symbol.",
            "The row states no substrate symbol.",
        ),
        meaning=Omitted,
    )
    substrate_uniprot_swiss_prot_accession: Field[str] = field(
        definition=_text(
            "The substrate's accession.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
    substrate_residue_amino_acid_type_position: Field[str] = field(
        definition=_text(
            "The substrate's residue, as the amino acid and its position.",
            "The row states no residue.",
        ),
        meaning=Omitted,
    )
    pubmed_ids: Field[str] = field(
        definition=_text(
            "The publications the workbook cites.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
