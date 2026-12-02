"""The variant headers, as the container states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.unip_iso import UnipIso


class VariantHeaderRows(SourceRelation[UnipIso]):
    options = SourceRelationOptions(
        name="variant_headers",
        contract=Contract(
            definition=Definition(
                grain="one row per variant record",
                identity=("header",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each variant record's header, one row per record.",
                    limitations=(
                        Limitation(
                            "A header is one text value; a relation states the "
                            "accession it names."
                        ),
                    ),
                ),
            ),
        ),
    )

    header: Field[str] = field(
        definition=FieldDefinition(
            "The record's header, as the container states it.",
            null_meaning="The record states no header.",
        ),
        meaning=Omitted,
    )
