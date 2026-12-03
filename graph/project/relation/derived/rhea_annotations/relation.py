"""The reactions each protein participates in, one row per participant and reaction."""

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

from project.relation.source.rhea.links import RheaLinks


rows = RheaLinks.row_source()


class RheaKey(Shape):
    uniprot_id: Selection[str]
    rhea_id: Selection[str]
    direction: Selection[str]


# A row with no accession cannot name a molecule, so the key takes the bare
# accession and group_by drops the row.
participants = rows.group_by(
    keys=RheaKey,
    by=lambda row: {
        "uniprot_id": row.id.alter_rows().drop_null(),
        "rhea_id": row.rhea_id.default_to(""),
        "direction": row.direction.default_to(""),
    },
)

participant_key = participants.shape.by


class RheaAnnotations(DerivedRelation(participants)):
    options = DerivedRelationOptions(
        name="rhea_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per participant and reaction the resource states",
                identity=("uniprot_id", "rhea_id", "direction"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the reactions each protein participates in, one row per "
                    "participant and reaction, so a consumer can follow a protein to the "
                    "reactions the resource places it in.",
                    limitations=(
                        Limitation(
                            "The resource states participation, not a role, so the row "
                            "does not say whether the protein is a substrate or a "
                            "product."
                        ),
                        Limitation(
                            "The participant is keyed by its accession, with no species, "
                            "because the resource states none."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one reaction and participant the resource states."
                    ),
                ),
            ),
        ),
    )

    uniprot_id = computed_field(
        participant_key.extract(lambda key: key.uniprot_id),
        definition=FieldDefinition("The participant's accession."),
        meaning=Omitted,
    )
    rhea_id = computed_field(
        participant_key.extract(lambda key: key.rhea_id),
        definition=FieldDefinition("The reaction's identifier."),
        meaning=Omitted,
    )
    direction = computed_field(
        participant_key.extract(lambda key: key.direction),
        definition=FieldDefinition(
            "The direction the reaction states.",
            null_meaning="The row states no direction.",
        ),
        meaning=Omitted,
    )
