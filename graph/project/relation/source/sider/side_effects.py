"""The side-effect rows, as the resource states them."""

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

from project.asset.sider import Sider


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class SiderSideEffects(SourceRelation[Sider]):
    options = SourceRelationOptions(
        name="side_effects",
        contract=Contract(
            definition=Definition(
                grain="one row per drug, concept and side effect",
                identity=("stitch_flat", "meddra_id", "concept_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the side effects the resource records, one row per drug, "
                    "concept and side effect.",
                    limitations=(
                        Limitation(
                            "A row is an association assembled from labels, not an "
                            "observation."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the fields are fixed by position.
    stitch_flat: Field[str] = field(
        definition=_text(
            "The drug's flat identifier.",
            "The row states no drug.",
        ),
        meaning=Omitted,
    )
    stitch_stereo: Field[str] = field(
        definition=_text(
            "The drug's stereo identifier.",
            "The row states no stereo identifier.",
        ),
        meaning=Omitted,
    )
    umls_id: Field[str] = field(
        definition=_text(
            "The concept's vocabulary identifier.",
            "The row states no concept.",
        ),
        meaning=Omitted,
    )
    concept_type: Field[str] = field(
        definition=_text(
            "The kind of concept the row states.",
            "The row states no concept kind.",
        ),
        meaning=Omitted,
    )
    meddra_id: Field[str] = field(
        definition=_text(
            "The side effect's identifier in the controlled vocabulary.",
            "The row states no side-effect identifier.",
        ),
        meaning=Omitted,
    )
    side_effect_name: Field[str] = field(
        definition=_text(
            "The side effect's name as the resource writes it.",
            "The row states no side-effect name.",
        ),
        meaning=Omitted,
    )
