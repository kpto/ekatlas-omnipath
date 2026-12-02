"""The transcription-factor rows, as the census states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.vaquerizales2009 import VaquerizalesCensus


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class VaquerizalesRows(SourceRelation[VaquerizalesCensus]):
    options = SourceRelationOptions(
        name="vaquerizales_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per locus the census classifies",
                identity=("ensembl_id", "hgnc_symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the loci the census classifies, one row per locus, with the "
                    "class, the Ensembl gene and the gene symbol.",
                    limitations=(
                        Limitation(
                            "A locus may state no gene symbol; the graph reads the rows "
                            "that do."
                        ),
                    ),
                ),
            ),
        ),
    )

    tf_class: Field[str] = field(
        name="class",
        definition=_text(
            "The class the census assigns the locus.",
            "The row states no class.",
        ),
        meaning=Omitted,
    )
    ensembl_id: Field[str] = field(
        name="ensembl_id",
        definition=_text(
            "The locus's Ensembl gene identifier.",
            "The row states no Ensembl gene.",
        ),
        meaning=Omitted,
    )
    dna_binding_family: Field[str] = field(
        name="interpro_dna_binding_family",
        definition=_text(
            "The DNA-binding family the census assigns.",
            "The row states no family.",
        ),
        meaning=Omitted,
    )
    hgnc_symbol: Field[str] = field(
        name="hgnc_symbol",
        definition=_text(
            "The locus's gene symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
