"""The structure-derived interaction rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.i3d import I3d


def _text(value, absence):
    return FieldDefinition(value, null_meaning=absence)


class I3dInteractions(SourceRelation[I3d]):
    options = SourceRelationOptions(
        name="structure_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per protein pair and entry",
                identity=("prot_a", "prot_b", "pdb_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein pairs the resource states, one row per pair and entry.",
                    limitations=(
                        Limitation("A row states the resource's own derivation, not an observed interaction."),
                    ),
                ),
            ),
        ),
    )

    # Declared by position: the file's header names end in digits, which a
    # declaration cannot use as attributes.
    prot_a: Field[str] = field(
        definition=_text("The first protein's accession.", "The row states no first protein."),
        meaning=Omitted,
    )
    prot_b: Field[str] = field(
        definition=_text("The second protein's accession.", "The row states no second protein."),
        meaning=Omitted,
    )
    rank_major: Field[str] = field(
        definition=_text("The major rank the resource states.", "The row states no rank."),
        meaning=Omitted,
    )
    rank_minor: Field[str] = field(
        definition=_text("The minor rank the resource states.", "The row states no rank."),
        meaning=Omitted,
    )
    evidence_kind: Field[str] = field(
        definition=_text("The evidence kind the resource states.", "The row states no kind."),
        meaning=Omitted,
    )
    pdb_id: Field[str] = field(
        definition=_text("The entry the pair was derived from.", "The row states no entry."),
        meaning=Omitted,
    )
