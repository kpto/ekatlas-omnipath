"""The non-coding RNA actions the graph's scope covers."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, any_of, computed_field,
)

from project.relation.source.ncrdeathdb.targets import NcRDeathDbTargets


rows = NcRDeathDbTargets.row_source().where(
    lambda row: any_of(
        row.tax_id.default_to("").equals("9606"),
        row.tax_id.default_to("").equals("10090"),
        row.tax_id.default_to("").equals("10116"),
    )
)


class NcRDeathActions(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ncrdeath_actions",
        contract=Contract(
            definition=Definition(
                grain="one row per RNA, gene, effect and reference",
                identity=("mirna_symbol", "gene_symbol", "action_mode", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the non-coding RNA actions the graph's scope covers, one row "
                    "per RNA, gene, effect and reference, so a consumer can follow which "
                    "non-coding RNAs are reported to act on a cell-death gene.",
                    limitations=(
                        Limitation(
                            "The rows are restricted to human, mouse and rat; a pair the "
                            "source states only in another organism is not read."
                        ),
                        Limitation(
                            "The effect is the source's own word and is not mapped onto "
                            "one vocabulary."
                        ),
                    ),
                ),
                claims=(Claim("One row is one RNA, gene and reference."),),
            ),
        ),
    )

    mirna_symbol = computed_field(
        rows.shape.mirna_symbol,
        definition=FieldDefinition(
            "The non-coding RNA's name as the source writes it.",
            null_meaning="The source states no RNA.",
        ),
        meaning=Omitted,
    )
    rna_category = computed_field(
        rows.shape.rna_category,
        definition=FieldDefinition(
            "The kind of non-coding RNA the row states.",
            null_meaning="The source states no kind.",
        ),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        rows.shape.gene_symbol,
        definition=FieldDefinition(
            "The target gene's symbol as the source writes it.",
            null_meaning="The source states no target.",
        ),
        meaning=Omitted,
    )
    action_mode = computed_field(
        rows.shape.action_mode,
        definition=FieldDefinition(
            "The effect the source reports for the pair.",
            null_meaning="The source reports no effect.",
        ),
        meaning=Omitted,
    )
    pmid = computed_field(
        rows.shape.pmid,
        definition=FieldDefinition(
            "The publication identifier the source records.",
            null_meaning="The source gives no reference.",
        ),
        meaning=Omitted,
    )
