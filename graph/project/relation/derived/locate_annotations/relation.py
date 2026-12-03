"""Each protein and the subcellular location the resource states for it."""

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
    all_of,
    any_of,
    computed_field,
)

from project.relation.source.locate.rows import LocateRows


# The resource states a localization against a reference's own source; the graph
# reads the references it cites from UniProt, whose accession it can key by.
rows = LocateRows.row_source().where(
    lambda row: all_of(
        any_of(
            row.source_name.default_to("").equals("UniProt/SPTrEMBL"),
            row.source_name.default_to("").equals("UniProtKB-SwissProt"),
        ),
        row.accn.default_to("").equals("").not_(),
        row.location.default_to("").equals("").not_(),
    )
)


class LocateKey(Shape):
    accn: Selection[str]
    location: Selection[str]


locations = rows.group_by(
    keys=LocateKey,
    by=lambda row: {
        "accn": row.accn.alter_rows().drop_null(),
        "location": row.location.default_to(""),
    },
)

location_key = locations.shape.by


class LocateAnnotations(DerivedRelation(locations)):
    options = DerivedRelationOptions(
        name="locate_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per protein accession and stated location",
                identity=("accn", "location"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the subcellular locations the resource states for a protein, "
                    "one row per protein and location, so a consumer can follow a protein "
                    "to the compartments the resource places it in.",
                    limitations=(
                        Limitation(
                            "The resource states a location against a cited reference; "
                            "the graph reads the references from UniProt and leaves those "
                            "from other sources."
                        ),
                        Limitation(
                            "The location is the resource's own wording and its "
                            "vocabulary identifier is carried as stated."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one protein accession and one location the resource "
                        "states."
                    ),
                ),
            ),
        ),
    )

    accn = computed_field(
        location_key.extract(lambda key: key.accn),
        definition=FieldDefinition("The protein's accession."),
        meaning=Omitted,
    )
    location = computed_field(
        location_key.extract(lambda key: key.location),
        definition=FieldDefinition(
            "The location the resource states.",
            null_meaning="The row states no location.",
        ),
        meaning=Omitted,
    )
