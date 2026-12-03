"""The mouse metabolite-receptor rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.mrclinksdb import Mrclinksdb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MrclinksdbMouseInteractions(SourceRelation[Mrclinksdb]):
    options = SourceRelationOptions(
        name="mrclinksdb_mouse_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per metabolite and receptor the resource links",
                identity=("mrid",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the mouse metabolite-receptor rows the resource states, one "
                    "row per link, with the identifiers it writes for both sides.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own record; it states no affinity "
                            "and no effect.",
                        ),
                    ),
                ),
            ),
        ),
    )

    mrid: Field[str] = field(
        definition=_text(
            "The resource's identifier for the link.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    hmdb_id: Field[str] = field(
        name="hmdb_id",
        definition=_text(
            "The metabolite's identifier.",
            "The row states no metabolite.",
        ),
        meaning=Omitted,
    )
    receptor_uniprot_id: Field[str] = field(
        name="receptor_uniprot_id",
        definition=_text(
            "The receptor's accession.",
            "The row states no receptor.",
        ),
        meaning=Omitted,
    )
