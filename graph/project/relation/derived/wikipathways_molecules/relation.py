"""The genes the pathway membership rows name, one row each."""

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

from project.relation.derived.wikipathways_molecules._members import (
    WikipathwaysGeneRows,
)


class WikipathwaysMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = WikipathwaysGeneRows.row_source().group_by(
    keys=WikipathwaysMoleculeKey,
    by=lambda row: {"symbol": row.symbol, "namespace": row.namespace},
)

molecule_key = molecules.shape.by


class WikipathwaysMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="wikipathways_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per gene the pathway membership rows name",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the genes the pathway membership rows name, one row each, so "
                    "a consumer can start from a gene.",
                    limitations=(
                        Limitation(
                            "A gene appears once however many pathways name it; the "
                            "gene system is the key, because the rows state no other "
                            "system."
                        ),
                    ),
                ),
                claims=(Claim("One row is one gene at least one pathway names."),),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The gene's identifier with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The identifier system the gene's key belongs to."),
        meaning=Omitted,
    )
