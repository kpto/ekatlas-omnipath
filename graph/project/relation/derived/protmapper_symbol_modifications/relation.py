"""The normalised modification sites, keyed by the gene names they carry."""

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

from project.relation.source.protmapper.modifications import ProtmapperRows


# The resource resolves each site onto both accessions and gene names; this
# relation reads the gene names, so a site can be followed in the symbol system
# the graph's other modification sources state.
rows = ProtmapperRows.row_source().where(
    lambda row: all_of(
        row.control_gene_name.default_to("").equals("").not_(),
        row.substrate_gene_name.default_to("").equals("").not_(),
        row.residue_type.default_to("").equals("").not_(),
        row.residue_position.default_to("").equals("").not_(),
    )
)


class ProtmapperSymbolKey(Shape):
    enzyme_key: Selection[str]
    substrate_key: Selection[str]
    residue: Selection[str]


pairs = rows.group_by(
    keys=ProtmapperSymbolKey,
    by=lambda row: {
        "enzyme_key": value_expression("HGNC:").append(
            row.control_gene_name.default_to("")
        ),
        "substrate_key": value_expression("HGNC:").append(
            row.substrate_gene_name.default_to("")
        ),
        "residue": row.residue_type.default_to("").append(
            row.residue_position.default_to("")
        ),
    },
)

pair_key = pairs.shape.by


class ProtmapperSymbolModifications(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="protmapper_symbol_modifications",
        contract=Contract(
            definition=Definition(
                grain="one row per enzyme symbol, substrate symbol and residue",
                identity=("enzyme_key", "substrate_key", "residue"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the modification sites the resource normalised, keyed by the "
                    "gene names it states, so a consumer can follow which enzymes act "
                    "on a protein and at which residue in the symbol system the graph's "
                    "other modification sources use.",
                    limitations=(
                        Limitation(
                            "The resource lists the sources it drew from and a belief "
                            "for each site; the graph reads the site and not the "
                            "evidence."
                        ),
                        Limitation(
                            "The gene names are keyed in the human gene system as the "
                            "resource states them."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one enzyme symbol, substrate symbol and residue the "
                        "resource normalised."
                    ),
                ),
            ),
        ),
    )

    enzyme_key = computed_field(
        pair_key.extract(lambda key: key.enzyme_key),
        definition=FieldDefinition("The enzyme's symbol with its system."),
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
