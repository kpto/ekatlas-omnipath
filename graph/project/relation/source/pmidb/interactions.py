"""The protein-metabolite interaction rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.pmidb import Pmidb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PmidbInteractions(SourceRelation[Pmidb]):
    options = SourceRelationOptions(
        name="pmidb_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per tested protein and metabolite pair",
                identity=("kegg", "uniprot_kb_id", "literature"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein-metabolite pairs the file states, one row per "
                    "pair with the resource's verdict, the technology and the "
                    "reference.",
                    limitations=(
                        Limitation(
                            "The file states a verdict for every tested pair; the "
                            "resource reads it and the graph keeps the pairs it calls "
                            "an interaction."
                        ),
                    ),
                ),
            ),
        ),
    )

    kegg: Field[str] = field(
        definition=_text(
            "The metabolite's identifier in the pathway system.",
            "The row states no metabolite.",
        ),
        meaning=Omitted,
    )
    uniprot_kb_id: Field[str] = field(
        definition=_text(
            "The protein's accession.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
    interaction: Field[str] = field(
        definition=_text(
            "The verdict the resource states for the pair.",
            "The row states no verdict.",
        ),
        meaning=Omitted,
    )
    literature: Field[str] = field(
        definition=_text(
            "The publications the resource cites for the pair.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
    technology: Field[str] = field(
        definition=_text(
            "The technology the resource used.",
            "The row states no technology.",
        ),
        meaning=Omitted,
    )
    sample_source: Field[str] = field(
        definition=_text(
            "The organism the sample came from.",
            "The row states no sample source.",
        ),
        meaning=Omitted,
    )
