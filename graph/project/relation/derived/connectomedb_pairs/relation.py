"""The human ligand-receptor pairs, one row each."""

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

from project.relation.source.connectomedb.ligand_receptor import ConnectomedbRows


# A row is read when both symbol cells state a human symbol: the resource writes
# the empty string or "no human ortholog" when a row's organism has none.
rows = ConnectomedbRows.row_source().where(
    lambda row: all_of(
        row.human_ligand_symbols.default_to("").equals("").not_(),
        row.human_ligand_symbols.default_to("").equals("no human ortholog").not_(),
        row.human_receptor_symbols.default_to("").equals("").not_(),
        row.human_receptor_symbols.default_to("").equals("no human ortholog").not_(),
    )
)


class ConnectomedbKey(Shape):
    ligand_gene_symbol: Selection[str]
    receptor_gene_symbol: Selection[str]
    ligand_location: Selection[str]
    receptor_location: Selection[str]


# A symbol cell states the symbol and its aliases; the symbol is the text before
# the alias list, which the resource opens with " (".
pairs = rows.group_by(
    keys=ConnectomedbKey,
    by=lambda row: {
        "ligand_gene_symbol": row.human_ligand_symbols.default_to("").before_separator(
            " ("
        ),
        "receptor_gene_symbol": row.human_receptor_symbols.default_to(
            ""
        ).before_separator(" ("),
        "ligand_location": row.ligand_location.default_to(""),
        "receptor_location": row.receptor_location.default_to(""),
    },
)

pair_key = pairs.shape.by


class ConnectomedbPairs(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="connectomedb_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per human ligand and receptor the resource states",
                identity=(
                    "ligand_gene_symbol",
                    "receptor_gene_symbol",
                    "ligand_location",
                    "receptor_location",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the human ligand-receptor pairs the resource records, one "
                    "row per pair, so a consumer can follow which ligand a receptor is "
                    "paired with.",
                    limitations=(
                        Limitation(
                            "A symbol cell's alias list is not carried; the graph keeps "
                            "the leading symbol."
                        ),
                        Limitation(
                            "The pair is the resource's own pairing and states no "
                            "effect."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one human ligand and receptor the resource records."
                    ),
                ),
            ),
        ),
    )

    ligand_gene_symbol = computed_field(
        pair_key.extract(lambda key: key.ligand_gene_symbol),
        definition=FieldDefinition("The ligand's gene symbol."),
        meaning=Omitted,
    )
    receptor_gene_symbol = computed_field(
        pair_key.extract(lambda key: key.receptor_gene_symbol),
        definition=FieldDefinition("The receptor's gene symbol."),
        meaning=Omitted,
    )
    ligand_location = computed_field(
        pair_key.extract(lambda key: key.ligand_location),
        definition=FieldDefinition(
            "The location the resource places the ligand in.",
            null_meaning="The resource states no ligand location.",
        ),
        meaning=Omitted,
    )
    receptor_location = computed_field(
        pair_key.extract(lambda key: key.receptor_location),
        definition=FieldDefinition(
            "The location the resource places the receptor in.",
            null_meaning="The resource states no receptor location.",
        ),
        meaning=Omitted,
    )
