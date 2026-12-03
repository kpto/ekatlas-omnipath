"""The validated interaction rows, as the workbook states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.mirecords import MiRecords


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MirecordsRows(SourceRelation[MiRecords]):
    options = SourceRelationOptions(
        name="mirecords_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per reported microRNA, target gene and reference",
                identity=("pubmed_id", "target_gene_name", "mirna_mature_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the validated interaction rows the resource states, one row "
                    "per pair, with the organism, the reference and the reported "
                    "effect.",
                    limitations=(
                        Limitation(
                            "A row is the resource's curation of one publication; it "
                            "states no binding site and no cell type.",
                        ),
                    ),
                ),
            ),
        ),
    )

    pubmed_id: Field[str] = field(
        name="pubmed_id",
        definition=_text(
            "The publication the row cites.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
    target_gene_species_scientific: Field[str] = field(
        name="target_gene_species_scientific",
        definition=_text(
            "The organism the target gene is stated for.",
            "The row states no organism.",
        ),
        meaning=Omitted,
    )
    target_gene_name: Field[str] = field(
        name="target_gene_name",
        definition=_text(
            "The target gene's symbol.",
            "The row states no target.",
        ),
        meaning=Omitted,
    )
    mirna_mature_id: Field[str] = field(
        name="mirna_mature_id",
        definition=_text(
            "The mature microRNA's name.",
            "The row states no microRNA.",
        ),
        meaning=Omitted,
    )
    mirna_regulation: Field[str] = field(
        name="mirna_regulation",
        definition=_text(
            "The effect the row reports, in the resource's own words.",
            "The row reports no effect.",
        ),
        meaning=Omitted,
    )
