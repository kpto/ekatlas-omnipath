"""The self-renewal rows, as the sheet states them."""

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

from project.asset.kirouac2010_selfrenewal import Kirouac2010SelfRenewal


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class KirouacSelfRenewal(SourceRelation[Kirouac2010SelfRenewal]):
    options = SourceRelationOptions(
        name="kirouac_selfrenewal",
        contract=Contract(
            definition=Definition(
                grain="one row per gene the sheet states",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the sheet states, one row per gene, with its "
                    "localisation class and its flags.",
                    limitations=(
                        Limitation(
                            "The sheet states a study's screen result; the graph reads "
                            "the flags as stated."
                        ),
                    ),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=_text("The gene's identifier.", "The row states no identifier."),
        meaning=Omitted,
    )
    symbol: Field[str] = field(
        definition=_text("The gene's symbol.", "The row states no symbol."),
        meaning=Omitted,
    )
    alias: Field[str] = field(
        definition=_text("The gene's alias.", "The row states no alias."),
        meaning=Omitted,
    )
    localization: Field[str] = field(
        definition=_text(
            "The localisation class the sheet states.",
            "The row states no class.",
        ),
        meaning=Omitted,
    )
    self_renewal: Field[str] = field(
        definition=_text(
            "The self-renewal flag the sheet states.",
            "The row states no self-renewal flag.",
        ),
        meaning=Omitted,
    )
    proliferation: Field[str] = field(
        definition=_text(
            "The proliferation flag the sheet states.",
            "The row states no proliferation flag.",
        ),
        meaning=Omitted,
    )
    k: Field[str] = field(
        definition=_text(
            "The count the sheet states.",
            "The row states no count.",
        ),
        meaning=Omitted,
    )
    reference: Field[str] = field(
        definition=_text(
            "The reference the sheet states.",
            "The row states no reference.",
        ),
        meaning=Omitted,
    )
