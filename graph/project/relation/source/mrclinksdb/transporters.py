"""The metabolite-transporter rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.mrclinksdb import Mrclinksdb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MrclinksdbTransporters(SourceRelation[Mrclinksdb]):
    options = SourceRelationOptions(
        name="mrclinksdb_transporters",
        contract=Contract(
            definition=Definition(
                grain="one row per metabolite and transporter the resource links",
                identity=("hmdb_id", "uniprot_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the metabolite-transporter rows the resource states, one row "
                    "per link, with the identifiers it writes for both sides.",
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
    uniprot_id: Field[str] = field(
        name="uniprot_id",
        definition=_text(
            "The transporter's accession.",
            "The row states no transporter.",
        ),
        meaning=Omitted,
    )
    gene_name: Field[str] = field(
        name="gene_name",
        definition=_text(
            "The transporter's gene symbol.",
            "The row states no symbol.",
        ),
        meaning=Omitted,
    )
