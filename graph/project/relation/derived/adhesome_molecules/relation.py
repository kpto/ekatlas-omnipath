"""The proteins the adhesion component list catalogues, one row each."""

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

from project.relation.source.adhesome_components.components import (
    AdhesomeComponentRows,
)


components = AdhesomeComponentRows.row_source()


class AdhesomeMoleculeKey(Shape):
    symbol: Selection[str]
    namespace: Selection[str]


molecules = components.group_by(
    keys=AdhesomeMoleculeKey,
    by=lambda row: {
        "symbol": value_expression("HGNC:").append(
            row.official_symbol.alter_rows().drop_null()
        ),
        "namespace": value_expression("HGNC"),
    },
)

molecule_key = molecules.shape.by


class AdhesomeMolecules(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="adhesome_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per protein the component list catalogues",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins the component list catalogues, one row each, so "
                    "a consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "The key is the symbol the resource writes; a symbol it "
                            "spells differently from another source is a separate row "
                            "unless the identity relation bridges them."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one protein the component list names."),
                ),
            ),
        ),
    )

    symbol = computed_field(
        molecule_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The protein's gene symbol, with its system."),
        meaning=Omitted,
    )
    namespace = computed_field(
        molecule_key.extract(lambda key: key.namespace),
        definition=FieldDefinition("The naming system the protein's key belongs to."),
        meaning=Omitted,
    )
