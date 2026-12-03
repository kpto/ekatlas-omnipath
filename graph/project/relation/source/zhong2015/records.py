"""The classified-gene rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.zhong2015 import Zhong2015


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Zhong2015Rows(SourceRelation[Zhong2015]):
    options = SourceRelationOptions(
        name="zhong2015_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and class the census states",
                identity=("symbol", "cam_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the census classifies, one row per gene with its "
                    "class code, its full name and the evidence counts the file states.",
                    limitations=(
                        Limitation(
                            "The class is a short code the census defines in its own "
                            "text; the file ships no legend."
                        ),
                    ),
                ),
            ),
        ),
    )

    symbol: Field[str] = field(
        definition=_text(
            "The gene's symbol as the census writes it.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
    entrezid: Field[str] = field(
        definition=_text(
            "The gene's Entrez identifier.",
            "The row states no Entrez identifier.",
        ),
        meaning=Omitted,
    )
    cam_type: Field[str] = field(
        definition=_text(
            "The class code the census states for the gene.",
            "The row states no class.",
        ),
        meaning=Omitted,
    )
    inter_pro: Field[str] = field(
        definition=_text(
            "The count the census states for InterPro evidence.",
            "The row states no InterPro count.",
        ),
        meaning=Omitted,
    )
    go: Field[str] = field(
        definition=_text(
            "The count the census states for GO evidence.",
            "The row states no GO count.",
        ),
        meaning=Omitted,
    )
    ncbi: Field[str] = field(
        definition=_text(
            "The count the census states for NCBI evidence.",
            "The row states no NCBI count.",
        ),
        meaning=Omitted,
    )
    sum: Field[str] = field(
        definition=_text(
            "The total the census states for the gene.",
            "The row states no total.",
        ),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=_text(
            "The gene's full name as the census writes it.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
