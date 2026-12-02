"""The domain-motif interactions, keyed by the accessions the resource states."""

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
    computed_field,
    value_expression,
)

from project.relation.source.lmpid.records import LmpidRecords


rows = LmpidRecords.row_source().where(
    lambda row: all_of(
        row.bait.default_to("").equals("").not_(),
        row.prey.default_to("").equals("").not_(),
    )
)


class LmpidKey(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    motif: Selection[str]
    position: Selection[str]


# The same pair and motif may be stated by several records; the graph keeps one.
pairs = rows.group_by(
    keys=LmpidKey,
    by=lambda row: {
        "left_key": value_expression("UNIPROT:").append(row.bait.default_to("")),
        "right_key": value_expression("UNIPROT:").append(row.prey.default_to("")),
        "motif": row.motif.default_to(""),
        "position": row.position.default_to(""),
    },
)

pair_key = pairs.shape.by


class LmpidInteractions(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="lmpid_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per pair of accessions, motif and position",
                identity=("left_key", "right_key", "motif", "position"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the domain-motif interactions the resource curates, keyed by "
                    "the two proteins' UniProt accessions, so a consumer can follow what "
                    "binds what through a short linear motif.",
                    limitations=(
                        Limitation(
                            "The record states a bait and a prey, not a direction of "
                            "action; the pair is read as the two proteins."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one domain-motif interaction the resource records."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        pair_key.extract(lambda key: key.left_key),
        definition=FieldDefinition("The bait protein's accession with its system."),
        meaning=Omitted,
    )
    right_key = computed_field(
        pair_key.extract(lambda key: key.right_key),
        definition=FieldDefinition("The prey protein's accession with its system."),
        meaning=Omitted,
    )
    motif = computed_field(
        pair_key.extract(lambda key: key.motif),
        definition=FieldDefinition(
            "The motif the interaction rests on.",
            null_meaning="The record states no motif.",
        ),
        meaning=Omitted,
    )
    position = computed_field(
        pair_key.extract(lambda key: key.position),
        definition=FieldDefinition(
            "The motif's position in the prey protein.",
            null_meaning="The record states no position.",
        ),
        meaning=Omitted,
    )
