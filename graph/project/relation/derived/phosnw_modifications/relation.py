"""The kinase-substrate sites, keyed by the symbols the resource states."""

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

from project.relation.source.phosnw.kinase_substrates import PhosnwRows


rows = PhosnwRows.row_source().where(
    lambda row: all_of(
        row.kinase.default_to("").equals("").not_(),
        row.substrate.default_to("").equals("").not_(),
        row.site.default_to("").equals("").not_(),
    )
)


class PhosnwKey(Shape):
    enzyme_key: Selection[str]
    substrate_key: Selection[str]
    residue: Selection[str]


# The same site may be stated for several peptides; the graph keeps one row per
# kinase, substrate and residue.
pairs = rows.group_by(
    keys=PhosnwKey,
    by=lambda row: {
        "enzyme_key": value_expression("HGNC:").append(row.kinase.default_to("")),
        "substrate_key": value_expression("HGNC:").append(
            row.substrate.default_to("")
        ),
        "residue": row.site.default_to(""),
    },
)

pair_key = pairs.shape.by


class PhosnwModifications(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="phosnw_modifications",
        contract=Contract(
            definition=Definition(
                grain="one row per kinase, substrate and residue",
                identity=("enzyme_key", "substrate_key", "residue"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the kinase-substrate sites the resource states, keyed by the "
                    "gene symbols it uses, so a consumer can follow which kinases act on "
                    "a protein and at which residue.",
                    limitations=(
                        Limitation(
                            "The resource states a score for each site; the graph reads "
                            "the site and not the score or the peptide."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one kinase, substrate and residue."),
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
    residue = computed_field(
        pair_key.extract(lambda key: key.residue),
        definition=FieldDefinition("The modified residue, one letter and its position."),
        meaning=Omitted,
    )
