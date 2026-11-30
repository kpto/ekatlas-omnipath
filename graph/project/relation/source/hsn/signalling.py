"""The signalling rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.hsn import Hsn


def _text(value, absence):
    return FieldDefinition(value, null_meaning=absence)


class HsnSignalling(SourceRelation[Hsn]):
    options = SourceRelationOptions(
        name="signalling",
        contract=Contract(
            definition=Definition(
                grain="one row per directed gene pair and sign",
                identity=("entrez_a", "entrez_b", "sign"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the directed gene pairs the network states, one row per pair and sign.",
                    limitations=(
                        Limitation("A row states the pair and its sign; it carries no reference."),
                    ),
                ),
            ),
        ),
    )

    # The file states one comment line and no header, so fields are positional.
    entrez_a: Field[str] = field(
        definition=_text("The first gene's identifier.", "The row states no first identifier."),
        meaning=Omitted,
    )
    sym_a: Field[str] = field(
        definition=_text("The first gene's symbol.", "The row states no first symbol."),
        meaning=Omitted,
    )
    entrez_b: Field[str] = field(
        definition=_text("The second gene's identifier.", "The row states no second identifier."),
        meaning=Omitted,
    )
    sym_b: Field[str] = field(
        definition=_text("The second gene's symbol.", "The row states no second symbol."),
        meaning=Omitted,
    )
    sign: Field[str] = field(
        definition=_text("The sign the network states for the pair.", "The row states no sign."),
        meaning=Omitted,
    )
