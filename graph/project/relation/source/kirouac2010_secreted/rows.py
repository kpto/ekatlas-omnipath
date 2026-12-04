"""The secreted-ligand rows, as the sheet states them."""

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

from project.asset.kirouac2010_secreted import Kirouac2010Secreted


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class KirouacSecreted(SourceRelation[Kirouac2010Secreted]):
    options = SourceRelationOptions(
        name="kirouac_secreted",
        contract=Contract(
            definition=Definition(
                grain="one row per gene the sheet states",
                identity=("gene",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the sheet states as secreted ligands, one row per "
                    "gene, with the condition and the assay.",
                    limitations=(
                        Limitation(
                            "The sheet states a study's own report; the graph reads the "
                            "condition and the assay as stated."
                        ),
                    ),
                ),
            ),
        ),
    )

    gene: Field[str] = field(
        definition=_text("The gene's symbol.", "The row states no gene."),
        meaning=Omitted,
    )
    differential_expression: Field[str] = field(
        definition=_text(
            "The condition the sheet states for the gene.",
            "The row states no condition.",
        ),
        meaning=Omitted,
    )
    network: Field[str] = field(
        definition=_text(
            "Whether the sheet places the gene in its network.",
            "The row states no network flag.",
        ),
        meaning=Omitted,
    )
    protein: Field[str] = field(
        definition=_text(
            "The assay the sheet states for the protein.",
            "The row states no assay.",
        ),
        meaning=Omitted,
    )
