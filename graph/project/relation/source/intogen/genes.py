"""The cancer-driver rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.intogen import Intogen


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class IntogenGenes(SourceRelation[Intogen]):
    options = SourceRelationOptions(
        name="intogen_genes",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and cohort the file reports",
                identity=("symbol", "cohort", "role"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the compendium rows the file states, one row per gene and "
                    "cohort, with the cancer type and the driver role.",
                    limitations=(
                        Limitation(
                            "A gene is reported once per cohort; the graph reads the "
                            "gene, the cancer type and the role.",
                        ),
                    ),
                ),
            ),
        ),
    )

    symbol: Field[str] = field(
        definition=_text(
            "The gene's symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    cohort: Field[str] = field(
        definition=_text(
            "The cohort the row is reported for.",
            "The row states no cohort.",
        ),
        meaning=Omitted,
    )
    cancer_type: Field[str] = field(
        name="cancer_type",
        definition=_text(
            "The cancer type the row is reported for.",
            "The row states no cancer type.",
        ),
        meaning=Omitted,
    )
    role: Field[str] = field(
        definition=_text(
            "The driver role the resource reports, in its own vocabulary.",
            "The row states no role.",
        ),
        meaning=Omitted,
    )
