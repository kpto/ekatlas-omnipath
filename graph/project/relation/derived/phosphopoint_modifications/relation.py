"""The kinase-substrate pairs, keyed by the symbols the file states."""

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

from project.relation.source.phosphopoint.kinase_substrates import PhosphoPointPairs


rows = PhosphoPointPairs.row_source().where(
    lambda row: all_of(
        row.kinase.default_to("").equals("").not_(),
        row.substrate.default_to("").equals("").not_(),
    )
)


class PhosphoPointKey(Shape):
    enzyme_key: Selection[str]
    substrate_key: Selection[str]


pairs = rows.group_by(
    keys=PhosphoPointKey,
    by=lambda row: {
        "enzyme_key": value_expression("HGNC:").append(row.kinase.default_to("")),
        "substrate_key": value_expression("HGNC:").append(
            row.substrate.default_to("")
        ),
    },
)

pair_key = pairs.shape.by


class PhosphoPointModifications(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="phosphopoint_modifications",
        contract=Contract(
            definition=Definition(
                grain="one row per kinase and substrate symbol",
                identity=("enzyme_key", "substrate_key"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the kinase-substrate pairs the resource relates, keyed by the "
                    "gene symbols it states, so a consumer can follow which kinases act "
                    "on a protein.",
                    limitations=(
                        Limitation(
                            "The resource states no residue and no position, so the pair "
                            "carries no site."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one kinase and substrate the resource relates."
                    ),
                ),
            ),
        ),
    )

    enzyme_key = computed_field(
        pair_key.extract(lambda key: key.enzyme_key),
        definition=FieldDefinition("The kinase's symbol with its system."),
        meaning=Omitted,
    )
    substrate_key = computed_field(
        pair_key.extract(lambda key: key.substrate_key),
        definition=FieldDefinition("The substrate's symbol with its system."),
        meaning=Omitted,
    )
