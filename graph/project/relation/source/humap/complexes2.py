"""The second release's complex rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.humap import Humap


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class Humap2Complexes(SourceRelation[Humap]):
    options = SourceRelationOptions(
        name="humap2_complexes",
        contract=Contract(
            definition=Definition(
                grain="one row per predicted complex of the second release",
                identity=("humap2_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the second release's predicted complexes, one row per "
                    "complex, with its confidence and the subunits it lists.",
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

    humap2_id: Field[str] = field(
        name="humap2_id",
        definition=_text(
            "The resource's own identifier for the complex.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    confidence: Field[str] = field(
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
