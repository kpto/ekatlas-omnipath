"""The PDB-entry rows, as the listing states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.uniprot_pdb import UniprotPdb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class UniprotPdbPairs(SourceRelation[UniprotPdb]):
    options = SourceRelationOptions(
        name="uniprot_pdb_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per PDB entry and accession the listing states",
                identity=("pdb", "accession"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the PDB entries the listing states, one row per entry and "
                    "the accession it maps to.",
                    limitations=(
                        Limitation(
                            "The listing states no chain; the graph reads the entry "
                            "as a chainless structure record."
                        ),
                    ),
                ),
            ),
        ),
    )

    pdb: Field[str] = field(
        definition=_text(
            "The PDB entry's identifier.",
            "The row states no entry.",
        ),
        meaning=Omitted,
    )
    accession: Field[str] = field(
        definition=_text(
            "The protein's accession.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
