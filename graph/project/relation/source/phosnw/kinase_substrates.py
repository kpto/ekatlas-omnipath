"""The kinase-substrate site rows, as the resource groups them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.phosnw import Phosnw


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PhosnwRows(SourceRelation[Phosnw]):
    options = SourceRelationOptions(
        name="phosnw_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per substrate, peptide, site and kinase",
                identity=("substrate", "site", "kinase"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the kinase-substrate sites the resource states, one row per "
                    "substrate, peptide, site and kinase.",
                    limitations=(
                        Limitation(
                            "The substrate is the header the resource groups the row "
                            "under; the row itself names the peptide, site and kinase."
                        ),
                    ),
                ),
            ),
        ),
    )

    substrate: Field[str] = field(
        definition=_text(
            "The substrate's gene symbol, from the header above the row.",
            "The row sits under no header.",
        ),
        meaning=Omitted,
    )
    peptide: Field[str] = field(
        definition=_text(
            "The peptide the resource states the site on.",
            "The row states no peptide.",
        ),
        meaning=Omitted,
    )
    site: Field[str] = field(
        definition=_text(
            "The residue and position the resource states.",
            "The row states no site.",
        ),
        meaning=Omitted,
    )
    kinase: Field[str] = field(
        definition=_text(
            "The kinase's gene symbol.",
            "The row states no kinase.",
        ),
        meaning=Omitted,
    )
    score: Field[str] = field(
        definition=_text(
            "The score the resource assigns the site.",
            "The row states no score.",
        ),
        meaning=Omitted,
    )
