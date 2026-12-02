"""The cargo rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.vesiclepedia import Vesiclepedia


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class VesiclepediaCargo(SourceRelation[Vesiclepedia]):
    options = SourceRelationOptions(
        name="vesicle_cargo",
        contract=Contract(
            definition=Definition(
                grain="one row per substance, kind of content and experiment",
                identity=("content_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the substances the resource reports as cargo, one row per "
                    "substance and experiment.",
                    limitations=(
                        Limitation(
                            "A row states that an experiment reports the substance; it "
                            "is not a measurement of quantity."
                        ),
                    ),
                ),
            ),
        ),
    )

    content_id: Field[str] = field(
        definition=_text("The row's identifier.", "The row states none."),
        meaning=Omitted,
    )
    content_type: Field[str] = field(
        definition=_text(
            "The kind of substance the row states, such as a protein or a messenger "
            "RNA.",
            "The row states no kind.",
        ),
        meaning=Omitted,
    )
    entrez_gene_id: Field[str] = field(
        definition=_text("The gene's identifier.", "The row states none."),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        definition=_text("The gene's symbol.", "The row states none."),
        meaning=Omitted,
    )
    species: Field[str] = field(
        definition=_text(
            "The species the experiment is stated for, which the row predicate names.",
            "The row states no species.",
        ),
        meaning=Omitted,
    )
