"""The secondary-accession lines, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.uniprot_sec import UniprotSec


class UniprotSecondaryRows(SourceRelation[UniprotSec]):
    options = SourceRelationOptions(
        name="uniprot_secondary_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per secondary-accession line the file states",
                identity=("line",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the secondary-accession lines the file states, one row per "
                    "line as the file writes it.",
                    limitations=(
                        Limitation(
                            "The file states one fixed-width pair per line; the graph "
                            "reads the line and separates the two accessions in a "
                            "relation."
                        ),
                    ),
                ),
            ),
        ),
    )

    line: Field[str] = field(
        definition=FieldDefinition(
            "The line as the file writes it, with the secondary and primary accessions.",
            null_meaning="The line states nothing.",
        ),
        meaning=Omitted,
    )
