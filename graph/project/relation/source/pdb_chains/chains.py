"""The structure-chain rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.pdb_chains import PdbChains


def _text(value, absence):
    return FieldDefinition(value, null_meaning=absence)


class PdbChainRows(SourceRelation[PdbChains]):
    options = SourceRelationOptions(
        name="chains",
        contract=Contract(
            definition=Definition(
                grain="one row per structure chain and protein range",
                identity=("pdb", "chain", "sp_primary"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the structure chains the table maps to proteins, one row per structure, chain and accession.",
                    limitations=(
                        Limitation(
                            "The row is the mapping's own cross-reference, not a claim about the molecule's state."
                        ),
                    ),
                ),
            ),
        ),
    )

    pdb: Field[str] = field(
        definition=_text("The structure identifier the table states.", "The table states no structure."),
        meaning=Omitted,
    )
    chain: Field[str] = field(
        definition=_text("The chain identifier the table states.", "The table states no chain."),
        meaning=Omitted,
    )
    sp_primary: Field[str] = field(
        definition=_text("The protein accession the chain maps to.", "The table states no accession."),
        meaning=Omitted,
    )
