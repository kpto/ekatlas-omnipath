"""The third release's complex rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.humap import Humap


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Humap3Complexes(SourceRelation[Humap]):
    options = SourceRelationOptions(
        name="humap3_complexes",
        contract=Contract(
            definition=Definition(
                grain="one row per predicted complex of the third release",
                identity=("humap3_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the third release's predicted complexes, one row per complex, "
                    "with its confidence and the subunits it lists.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own prediction; it states no "
                            "method beyond the resource's."
                        ),
                    ),
                ),
            ),
        ),
    )

    humap3_id: Field[str] = field(
        name="humap3_id",
        definition=_text(
            "The resource's own identifier for the complex.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    complexconfidence: Field[str] = field(
        name="complexconfidence",
        definition=_text(
            "The confidence the resource states.",
            "The row states no confidence.",
        ),
        meaning=Omitted,
    )
    uniprot_accs: Field[str] = field(
        name="uniprot_accs",
        definition=_text(
            "The accessions the resource lists, as it separates them.",
            "The row lists no accession.",
        ),
        meaning=Omitted,
    )
    genenames: Field[str] = field(
        definition=_text(
            "The gene names the resource lists, as it separates them.",
            "The row lists no gene name.",
        ),
        meaning=Omitted,
    )
