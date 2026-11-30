"""The variant rows, as the archive states them."""

from ekatlas import (
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.clinvar import ClinVar


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ClinVarVariants(SourceRelation[ClinVar]):
    options = SourceRelationOptions(
        name="variants",
        contract=Contract(
            definition=Definition(
                grain="one row per variant the archive classifies",
                identity=("alleleid",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the variant classifications the archive states, one row per "
                    "variant, with the gene, the significance and the condition "
                    "identifiers.",
                    limitations=(
                        Limitation(
                            "A row is the archive's classification of a variant, not a "
                            "patient and not a diagnosis."
                        ),
                    ),
                ),
            ),
        ),
    )

    alleleid: Field[str] = field(
        definition=_text(
            "The archive's identifier for the allele.",
            "The row states no allele identifier.",
        ),
        meaning=Omitted,
    )
    genesymbol: Field[str] = field(
        definition=_text(
            "The gene's symbol.",
            "The row states no gene.",
        ),
        meaning=Omitted,
    )
    clinsigsimple: Field[str] = field(
        definition=_text(
            "The simplified classification the archive states.",
            "The row states no classification.",
        ),
        meaning=Omitted,
    )
    clinicalsignificance: Field[str] = field(
        definition=_text(
            "The classification as the archive writes it.",
            "The row states no classification.",
        ),
        meaning=Omitted,
    )
    phenotypeids: Field[str] = field(
        definition=_text(
            "The condition identifiers the row states, in the systems it names.",
            "The row states no condition identifier.",
        ),
        meaning=Omitted,
    )
    phenotypelist: Field[str] = field(
        definition=_text(
            "The condition names the row states.",
            "The row states no condition name.",
        ),
        meaning=Omitted,
    )
    rcvaccession: Field[str] = field(
        definition=_text(
            "The archive's record accession for the variant and condition.",
            "The row states no accession.",
        ),
        meaning=Omitted,
    )
