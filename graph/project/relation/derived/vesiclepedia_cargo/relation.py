"""The substances the resource reports, one row per gene and kind."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, Selection, Shape,
    computed_field,
)

from project.relation.source.vesiclepedia.cargo import VesiclepediaCargo


cargo = VesiclepediaCargo.row_source()


class CargoClaimKey(Shape):
    gene_symbol: Selection[str]
    content_type: Selection[str]


claims = cargo.group_by(
    keys=CargoClaimKey,
    by=lambda row: {
        "gene_symbol": row.gene_symbol,
        "content_type": row.content_type,
    },
)

claim_key = claims.shape.by


class VesiclepediaCargoClaims(DerivedRelation(claims)):
    options = DerivedRelationOptions(
        name="vesiclepedia_cargo_claims",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and kind of substance the resource reports",
                identity=("gene_symbol", "content_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the substances the resource reports for a gene, one row per "
                    "gene and kind, so a consumer can read what a gene was found to "
                    "carry without reading the experiment each report came from.",
                    limitations=(
                        Limitation(
                            "A gene the resource reports in many experiments supplies "
                            "one row, so the row does not say how often or where."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene and one kind of substance the resource "
                        "reports for it."
                    ),
                ),
            ),
        ),
    )

    gene_symbol = computed_field(
        claim_key.extract(lambda key: key.gene_symbol),
        definition=FieldDefinition("The gene's symbol."),
        meaning=Omitted,
    )
    content_type = computed_field(
        claim_key.extract(lambda key: key.content_type),
        definition=FieldDefinition("The kind of substance the resource reports."),
        meaning=Omitted,
    )
