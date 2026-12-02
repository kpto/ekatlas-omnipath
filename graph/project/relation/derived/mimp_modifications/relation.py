"""The kinase-substrate pairs the site rows state, one row per pair and residue."""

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

from project.relation.derived.mimp_modifications._expand import MimpKinaseRows


rows = MimpKinaseRows.row_source().where(
    lambda row: row.kinase_symbol.equals("").not_()
)


class MimpModificationKey(Shape):
    enzyme_key: Selection[str]
    substrate_key: Selection[str]
    residue: Selection[str]


pairs = rows.group_by(
    keys=MimpModificationKey,
    by=lambda row: {
        "enzyme_key": value_expression("HGNC:").append(row.kinase_symbol),
        "substrate_key": value_expression("HGNC:").append(row.substrate_symbol),
        "residue": row.residue,
    },
)

pair_key = pairs.shape.by


class MimpModifications(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="mimp_modifications",
        contract=Contract(
            definition=Definition(
                grain="one row per kinase, substrate and modified residue",
                identity=("enzyme_key", "substrate_key", "residue"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the kinase-substrate pairs with the residue each one "
                    "modifies, one row per pair and residue, so a consumer can follow "
                    "which enzymes act on a protein and at which residue.",
                    limitations=(
                        Limitation(
                            "A kinase name that is a group rather than a molecule is "
                            "not read, so a pair only a group names is absent."
                        ),
                        Limitation(
                            "A site the resource repeats across attributed databases "
                            "supplies one row, so the row does not say which database "
                            "or publication supports it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one kinase, substrate and residue the resource's "
                        "sites state."
                    ),
                ),
            ),
        ),
    )

    enzyme_key = computed_field(
        pair_key.extract(lambda key: key.enzyme_key),
        definition=FieldDefinition("The kinase's symbol, with its system."),
        meaning=Omitted,
    )
    substrate_key = computed_field(
        pair_key.extract(lambda key: key.substrate_key),
        definition=FieldDefinition("The substrate's symbol, with its system."),
        meaning=Omitted,
    )
    residue = computed_field(
        pair_key.extract(lambda key: key.residue),
        definition=FieldDefinition(
            "The modified residue: its letter and its position in the protein."
        ),
        meaning=Omitted,
    )
