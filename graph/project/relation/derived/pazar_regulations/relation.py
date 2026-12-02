"""The factors and target genes the binding sites state, one row per pair."""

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
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.relation.source.pazar.tf_targets import PazarSiteRows


rows = PazarSiteRows.row_source()


class PazarPairKey(Shape):
    left_key: Selection[str]
    right_key: Selection[str]


pairs = rows.group_by(
    keys=PazarPairKey,
    by=lambda row: {
        "left_key": value_expression("HGNC:").append(
            regex_capture(
                row.tf_protein.alter_rows().drop_null(),
                value_expression("^([A-Z0-9-]+)_HUMAN$"),
            )
        ),
        "right_key": value_expression("ENSEMBL:").append(
            row.target_ensembl.alter_rows().drop_null()
        ),
    },
)

pair_key = pairs.shape.by


class PazarRegulations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="pazar_regulations",
        contract=Contract(
            definition=Definition(
                grain="one row per factor and target gene",
                identity=("left_key", "right_key", "asserted_by"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the factor and target gene pairs the resource's binding sites "
                    "state, one row per pair, so a consumer can follow a factor to the "
                    "genes its sites are assigned to.",
                    limitations=(
                        Limitation(
                            "A pair appears once however many sites and publications "
                            "state it, so the row does not say how many sites support "
                            "it."
                        ),
                        Limitation(
                            "The resource states positions and assays, not an effect on "
                            "the gene; the row's sign is absent."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one factor and target gene pair the resource's "
                        "sites state."
                    ),
                ),
            ),
        ),
    )

    left_key = computed_field(
        pair_key.extract(lambda key: key.left_key),
        definition=FieldDefinition(
            "The factor's symbol as the resource writes it, with its system."
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        pair_key.extract(lambda key: key.right_key),
        definition=FieldDefinition(
            "The target gene's identifier, with its system."
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("PAZAR"),
        definition=FieldDefinition("The resource that states the pair."),
        meaning=Omitted,
    )
