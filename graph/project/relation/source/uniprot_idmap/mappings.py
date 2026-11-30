"""The cross-reference rows, as the file states them."""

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

from project.asset.uniprot_idmap import UniprotIdMap


class UniprotIdMapMappings(SourceRelation[UniprotIdMap]):
    options = SourceRelationOptions(
        name="mappings",
        contract=Contract(
            definition=Definition(
                grain="one row per accession, identifier system and identifier",
                identity=("uniprot", "id_type", "identifier"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the other systems' identifiers each accession is known by, "
                    "one row per accession, system and identifier.",
                    limitations=(
                        Limitation(
                            "A row is the authority's own cross-reference; it is not "
                            "evidence that two identifiers denote the same molecule "
                            "beyond what the authority curates."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the three fields are fixed by position.
    uniprot: Field[str] = field(
        definition=FieldDefinition(
            "The accession, from the file's first column.",
            null_meaning="The source states no accession.",
        ),
        meaning=Omitted,
    )
    id_type: Field[str] = field(
        definition=FieldDefinition(
            "The identifier system, from the file's second column.",
            null_meaning="The source states no system.",
        ),
        meaning=Omitted,
    )
    identifier: Field[str] = field(
        definition=FieldDefinition(
            "The identifier in that system, from the file's third column.",
            null_meaning="The source states no identifier.",
        ),
        meaning=Omitted,
    )
