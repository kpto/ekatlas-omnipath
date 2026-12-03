"""The factor and microRNA lines, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.encode import Encode


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class EncodeTfMirnaRows(SourceRelation[Encode]):
    options = SourceRelationOptions(
        name="encode_tf_mirna_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per relation the file states",
                identity=("first_token", "relation_tag", "second_token"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the relations the file states, one row per line with the two "
                    "endpoints and the tag that says which is written first.",
                    limitations=(
                        Limitation(
                            "The file states no header, so the three fields are fixed by "
                            "their position on the line."
                        ),
                    ),
                ),
            ),
        ),
    )

    first_token: Field[str] = field(
        definition=_text(
            "The first endpoint on the line, from the first column.",
            "The line states no first endpoint.",
        ),
        meaning=Omitted,
    )
    relation_tag: Field[str] = field(
        definition=_text(
            "The tag the line states between its endpoints, naming the order it writes "
            "them.",
            "The line states no tag.",
        ),
        meaning=Omitted,
    )
    second_token: Field[str] = field(
        definition=_text(
            "The second endpoint on the line, from the third column.",
            "The line states no second endpoint.",
        ),
        meaning=Omitted,
    )
