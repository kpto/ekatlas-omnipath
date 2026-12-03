"""The mouse metabolite-transporter rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.mrclinksdb import Mrclinksdb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MrclinksdbMouseTransporters(SourceRelation[Mrclinksdb]):
    options = SourceRelationOptions(
        name="mrclinksdb_mouse_transporters",
        contract=Contract(
            definition=Definition(
                grain="one row per metabolite and transporter the resource links",
                identity=("hmdb_id", "mouse_uniprot"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the mouse metabolite-transporter rows the resource states, "
                    "one row per link, with the identifiers it writes for both sides.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own record; it states no direction "
                            "and no rate.",
                        ),
                    ),
                ),
            ),
        ),
    )

    hmdb_id: Field[str] = field(
        name="hmdb_id",
        definition=_text(
            "The metabolite's identifier.",
            "The row states no metabolite.",
        ),
        meaning=Omitted,
    )
    mouse_uniprot: Field[str] = field(
        name="mouse_uniprot",
        definition=_text(
            "The transporter's accession.",
            "The row states no transporter.",
        ),
        meaning=Omitted,
    )
    mouse_gene_symbol: Field[str] = field(
        name="mouse_gene_symbol",
        definition=_text(
            "The transporter's gene symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
