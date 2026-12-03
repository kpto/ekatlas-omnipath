"""The tested-pair rows, as the workbook states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.wojtowicz2020 import Wojtowicz2020


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class WojtowiczRows(SourceRelation[Wojtowicz2020]):
    options = SourceRelationOptions(
        name="wojtowicz_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per protein pair the screen tests",
                identity=("prey_gene_name", "bait_gene_name"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pairs the screen tests, one row per pair with the two "
                    "proteins' gene names, the screen's binding call and its "
                    "measurement summary.",
                    limitations=(
                        Limitation(
                            "A few pairs state a non-human construct in place of a gene "
                            "name."
                        ),
                    ),
                ),
            ),
        ),
    )

    prey_gene_name: Field[str] = field(
        definition=_text(
            "The prey protein's gene name.",
            "The row states no prey gene name.",
        ),
        meaning=Omitted,
    )
    bait_gene_name: Field[str] = field(
        definition=_text(
            "The bait protein's gene name.",
            "The row states no bait gene name.",
        ),
        meaning=Omitted,
    )
    binding_bothorientations: Field[str] = field(
        definition=_text(
            "The screen's call, whether the pair bound in both orientations.",
            "The row states no call.",
        ),
        meaning=Omitted,
    )
    prey_bait_foldoverbackground_average: Field[str] = field(
        definition=_text(
            "The average fold over background the screen states.",
            "The row states no measurement.",
        ),
        meaning=Omitted,
    )
    ppi_status: Field[str] = field(
        definition=_text(
            "Whether the screen states the pair was previously reported.",
            "The row states no status.",
        ),
        meaning=Omitted,
    )
