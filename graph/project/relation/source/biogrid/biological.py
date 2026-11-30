"""The binary physical interaction rows, as the file states them."""

from ekatlas import (
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.biogrid import Biogrid


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class BiogridInteractions(SourceRelation[Biogrid]):
    options = SourceRelationOptions(
        name="biological",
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
                    "Read the binary physical interactions the resource records, one "
                    "row per pair, experimental system and publication.",
                    limitations=(
                        Limitation(
                            "A row is one curation of one publication; the same pair "
                            "appears once per experiment that supports it."
                        ),
                    ),
                ),
            ),
        ),
    )

    biogrid_interaction_id: Field[str] = field(
        definition=_text(
            "The source's own identifier for the interaction.",
            "The source states no interaction identifier.",
        ),
        meaning=Omitted,
    )
    entrez_gene_interactor_a: Field[str] = field(
        definition=_text(
            "The gene identifier the source states for the first interactor.",
            "The source states no identifier for the first interactor.",
        ),
        meaning=Omitted,
    )
    entrez_gene_interactor_b: Field[str] = field(
        definition=_text(
            "The gene identifier the source states for the second interactor.",
            "The source states no identifier for the second interactor.",
        ),
        meaning=Omitted,
    )
    biogrid_id_interactor_a: Field[str] = field(
        definition=_text(
            "The source's own molecule identifier for the first interactor.",
            "The source states none.",
        ),
        meaning=Omitted,
    )
    biogrid_id_interactor_b: Field[str] = field(
        definition=_text(
            "The source's own molecule identifier for the second interactor.",
            "The source states none.",
        ),
        meaning=Omitted,
    )
    official_symbol_interactor_a: Field[str] = field(
        definition=_text(
            "The gene symbol the source states for the first interactor.",
            "The source states no symbol.",
        ),
        meaning=Omitted,
    )
    official_symbol_interactor_b: Field[str] = field(
        definition=_text(
            "The gene symbol the source states for the second interactor.",
            "The source states no symbol.",
        ),
        meaning=Omitted,
    )
    experimental_system: Field[str] = field(
        definition=_text(
            "The experimental system the source records for the interaction.",
            "The source records no system.",
        ),
        meaning=Omitted,
    )
    experimental_system_type: Field[str] = field(
        definition=_text(
            "The kind of experiment the source records for the interaction.",
            "The source records no kind.",
        ),
        meaning=Omitted,
    )
    author: Field[str] = field(
        definition=_text(
            "The publication's first author the source records.",
            "The source records no author.",
        ),
        meaning=Omitted,
    )
    pubmed_id: Field[str] = field(
        definition=_text(
            "The publication identifier the source records.",
            "The source gives no reference.",
        ),
        meaning=Omitted,
    )
    organism_interactor_a: Field[str] = field(
        definition=_text(
            "The organism the source states for the first interactor.",
            "The source states no organism.",
        ),
        meaning=Omitted,
    )
    organism_interactor_b: Field[str] = field(
        definition=_text(
            "The organism the source states for the second interactor.",
            "The source states no organism.",
        ),
        meaning=Omitted,
    )
    throughput: Field[str] = field(
        definition=_text(
            "The throughput the source records for the experiment.",
            "The source records no throughput.",
        ),
        meaning=Omitted,
    )
    source_database: Field[str] = field(
        definition=_text(
            "The database the source attributes the row to.",
            "The source names none.",
        ),
        meaning=Omitted,
    )
