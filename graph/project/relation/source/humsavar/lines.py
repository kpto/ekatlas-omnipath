"""The missense-variant lines, as the file states them."""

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

from project.asset.humsavar import Humsavar


class HumsavarLines(SourceRelation[Humsavar]):
    options = SourceRelationOptions(
        name="humsavar_lines",
        contract=Contract(
            definition=Definition(
                grain="one row per line the file states",
                identity=("line",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the lines the file states, so a relation can state the fields "
                    "the file lays out by position.",
                    limitations=(
                        Limitation(
                            "The line is read as one value; the fields are stated by a "
                            "relation, not by this decode."
                        ),
                    ),
                ),
            ),
        ),
    )

    line: Field[str] = field(
        definition=FieldDefinition(
            "The line, as the file states it.",
            null_meaning="The line is absent.",
        ),
        meaning=Omitted,
    )
