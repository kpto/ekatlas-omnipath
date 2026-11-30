"""The drug-gene interaction rows, as the file states them."""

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

from project.asset.dgidb import Dgidb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class DgidbInteractions(SourceRelation[Dgidb]):
    options = SourceRelationOptions(
        name="interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per gene, drug, asserting database and reported action",
                identity=(
                    "gene_name",
                    "drug_concept_id",
                    "interaction_source_db_name",
                    "interaction_type",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the drug-gene interactions the merged resource reports, one "
                    "row per gene, drug, asserting database and action.",
                    limitations=(
                        Limitation(
                            "A row is one database's report as the merged resource "
                            "carries it; the merge adds no evidence of its own."
                        ),
                    ),
                ),
            ),
        ),
    )

    gene_name: Field[str] = field(
        definition=_text(
            "The gene symbol the resource states.",
            "The resource states no gene symbol.",
        ),
        meaning=Omitted,
    )
    drug_concept_id: Field[str] = field(
        definition=_text(
            "The drug's identifier, prefixed with the identifier system the resource "
            "states.",
            "The resource states no drug identifier.",
        ),
        meaning=Omitted,
    )
    interaction_type: Field[str] = field(
        definition=_text(
            "The action the asserting database reports, in its own vocabulary.",
            "The asserting database reports no action.",
        ),
        meaning=Omitted,
    )
    interaction_score: Field[float] = field(
        definition=FieldDefinition(
            "The score the asserting database reports for the pair.",
            null_meaning="The database reports no score.",
        ),
        meaning=Omitted,
    )
    interaction_source_db_name: Field[str] = field(
        definition=_text(
            "The database the resource attributes the row to.",
            "The resource names no database.",
        ),
        meaning=Omitted,
    )
