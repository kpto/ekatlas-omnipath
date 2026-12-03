"""Each entry and the enzyme class the knowledgebase states for it."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    Selection,
    Shape,
    computed_field,
)

from project.relation.source.uniprot.entries import UniprotEntryRows


# An entry the knowledgebase states without an enzyme class contributes no row.
rows = UniprotEntryRows.row_source().where(
    lambda row: row.ec_number.default_to("").equals("").not_()
)


class UniprotKey(Shape):
    entry: Selection[str]
    ec_number: Selection[str]


enzyme_classes = rows.group_by(
    keys=UniprotKey,
    by=lambda row: {
        "entry": row.entry.alter_rows().drop_null(),
        "ec_number": row.ec_number.default_to(""),
    },
)

entry_key = enzyme_classes.shape.by


class UniprotAnnotations(DerivedRelation(enzyme_classes)):
    options = DerivedRelationOptions(
        name="uniprot_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per entry and enzyme class the knowledgebase states",
                identity=("entry", "ec_number"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the enzyme class the knowledgebase assigns each entry, one row "
                    "per entry and class, so a consumer can follow a protein to the "
                    "enzyme class it is assigned.",
                    limitations=(
                        Limitation(
                            "The enzyme class is the knowledgebase's own code, carried "
                            "as stated and not resolved onto a vocabulary."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one entry and enzyme class the knowledgebase states."),
                ),
            ),
        ),
    )

    entry = computed_field(
        entry_key.extract(lambda key: key.entry),
        definition=FieldDefinition("The entry's accession."),
        meaning=Omitted,
    )
    ec_number = computed_field(
        entry_key.extract(lambda key: key.ec_number),
        definition=FieldDefinition(
            "The enzyme class the knowledgebase states.",
            null_meaning="The row states no class.",
        ),
        meaning=Omitted,
    )
