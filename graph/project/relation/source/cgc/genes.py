"""The cancer gene rows, as the census states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.cgc import Cgc


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CgcGenes(SourceRelation[Cgc]):
    options = SourceRelationOptions(
        name="cgc_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per gene the census lists",
                identity=("gene_symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the census lists, one row per gene, with the role it "
                    "plays in cancer.",
                    limitations=(
                        Limitation(
                            "The census states one row per gene; the graph reads the gene "
                            "and its role and not the tumour types."
                        ),
                    ),
                ),
            ),
        ),
    )

    gene_symbol: Field[str] = field(
        name="gene_symbol",
        definition=_text(
            "The gene's symbol as the census writes it.",
            "The row states no gene.",
        ),
        meaning=Omitted,
    )
    role_in_cancer: Field[str] = field(
        name="role_in_cancer",
        definition=_text(
            "The role the census states for the gene.",
            "The row states no role.",
        ),
        meaning=Omitted,
    )
    tier: Field[str] = field(
        definition=_text(
            "The evidence tier the census assigns the gene.",
            "The row states no tier.",
        ),
        meaning=Omitted,
    )
