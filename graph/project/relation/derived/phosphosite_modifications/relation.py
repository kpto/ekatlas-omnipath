"""The enzyme-substrate pairs the export states, keyed by the two accessions."""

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

from project.relation.derived.phosphosite_modifications._stage import (
    PhosphositeResolvedRows,
)


rows = PhosphositeResolvedRows.row_source()


class PhosphositePairKey(Shape):
    enzyme_accession: Selection[str]
    substrate_accession: Selection[str]


# The export states a relation per modification; the graph reads the pair once
# however many sites the export records.
pairs = rows.group_by(
    keys=PhosphositePairKey,
    by=lambda row: {
        "enzyme_accession": row.kinase_uniprot,
        "substrate_accession": row.substrate_uniprot,
    },
)

pair_key = pairs.shape.by


class PhosphositeModifications(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="phosphosite_modifications",
        contract=Contract(
            definition=Definition(
                grain="one row per enzyme and substrate the export relates",
                identity=("enzyme_key", "substrate_key"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the enzyme-substrate relations the export states, keyed by the "
                    "two accessions, so a consumer can follow which enzyme acts on which "
                    "protein.",
                    limitations=(
                        Limitation(
                            "The graph reads the pair and leaves the site, the "
                            "modification and the evidence, because the export states "
                            "the modification through a shared reference the graph does "
                            "not resolve here."
                        ),
                        Limitation(
                            "A catalysis whose molecule reference the export's reference "
                            "table does not define contributes no row."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one enzyme and substrate the export relates, with "
                        "its accessions."
                    ),
                ),
            ),
        ),
    )

    enzyme_key = computed_field(
        value_expression("UNIPROT:").append(
            pair_key.extract(lambda key: key.enzyme_accession)
        ),
        definition=FieldDefinition("The enzyme's accession with its system."),
        meaning=Omitted,
    )
    substrate_key = computed_field(
        value_expression("UNIPROT:").append(
            pair_key.extract(lambda key: key.substrate_accession)
        ),
        definition=FieldDefinition("The substrate's accession with its system."),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("PhosphoSitePlus"),
        definition=FieldDefinition("The resource that states the relation."),
        meaning=Omitted,
    )
