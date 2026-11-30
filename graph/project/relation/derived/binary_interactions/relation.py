"""The binary physical interactions the graph's scope covers."""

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
    all_of,
    any_of,
    computed_field,
)

from project.relation.source.biogrid.biological import BiogridInteractions


rows = BiogridInteractions.row_source().where(
    lambda row: all_of(
        any_of(
            row.organism_interactor_a.default_to("").equals("9606"),
            row.organism_interactor_a.default_to("").equals("10090"),
            row.organism_interactor_a.default_to("").equals("10116"),
        ),
        any_of(
            row.organism_interactor_b.default_to("").equals("9606"),
            row.organism_interactor_b.default_to("").equals("10090"),
            row.organism_interactor_b.default_to("").equals("10116"),
        ),
    )
)


class BinaryInteractions(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="binary_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction pair, experimental system and publication",
                identity=(
                    "biogrid_interaction_id",
                    "experimental_system",
                    "pubmed_id",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the binary physical interactions the graph's scope covers, "
                    "so a consumer can follow a molecule to what it physically binds.",
                    limitations=(
                        Limitation(
                            "The rows are restricted to the organisms the scope names, "
                            "human, mouse and rat; a pair the source states only in "
                            "another organism is not read here."
                        ),
                        Limitation(
                            "A physical interaction carries no direction and no sign, "
                            "and the source states it once for each experiment that "
                            "supports it."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one pair, experimental system and publication."),
                    Claim(
                        "Every row states the organism of both interactors as the "
                        "source writes it."
                    ),
                ),
            ),
        ),
    )

    biogrid_interaction_id = computed_field(
        rows.shape.biogrid_interaction_id,
        definition=FieldDefinition(
            "The source's own identifier for the interaction."
        ),
        meaning=Omitted,
    )
    entrez_gene_interactor_a = computed_field(
        rows.shape.entrez_gene_interactor_a,
        definition=FieldDefinition(
            "The gene identifier the source states for the first interactor.",
            null_meaning="The source states no identifier for the first interactor.",
        ),
        meaning=Omitted,
    )
    entrez_gene_interactor_b = computed_field(
        rows.shape.entrez_gene_interactor_b,
        definition=FieldDefinition(
            "The gene identifier the source states for the second interactor.",
            null_meaning="The source states no identifier for the second interactor.",
        ),
        meaning=Omitted,
    )
    official_symbol_interactor_a = computed_field(
        rows.shape.official_symbol_interactor_a,
        definition=FieldDefinition(
            "The gene symbol the source states for the first interactor.",
            null_meaning="The source states no symbol.",
        ),
        meaning=Omitted,
    )
    official_symbol_interactor_b = computed_field(
        rows.shape.official_symbol_interactor_b,
        definition=FieldDefinition(
            "The gene symbol the source states for the second interactor.",
            null_meaning="The source states no symbol.",
        ),
        meaning=Omitted,
    )
    experimental_system = computed_field(
        rows.shape.experimental_system,
        definition=FieldDefinition(
            "The experimental system the source records for the interaction.",
            null_meaning="The source records no system.",
        ),
        meaning=Omitted,
    )
    experimental_system_type = computed_field(
        rows.shape.experimental_system_type,
        definition=FieldDefinition(
            "The kind of experiment the source records for the interaction.",
            null_meaning="The source records no kind.",
        ),
        meaning=Omitted,
    )
    throughput = computed_field(
        rows.shape.throughput,
        definition=FieldDefinition(
            "The throughput the source records for the experiment.",
            null_meaning="The source records no throughput.",
        ),
        meaning=Omitted,
    )
    pubmed_id = computed_field(
        rows.shape.pubmed_id,
        definition=FieldDefinition(
            "The publication identifier the source records.",
            null_meaning="The source gives no reference.",
        ),
        meaning=Omitted,
    )
    source_database = computed_field(
        rows.shape.source_database,
        definition=FieldDefinition(
            "The database the source attributes the row to.",
            null_meaning="The source names none.",
        ),
        meaning=Omitted,
    )
    organism_interactor_a = computed_field(
        rows.shape.organism_interactor_a,
        definition=FieldDefinition(
            "The organism the source states for the first interactor."
        ),
        meaning=Omitted,
    )
