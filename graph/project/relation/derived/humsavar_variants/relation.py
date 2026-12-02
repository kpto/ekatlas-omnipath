"""The missense variants the file states, one row per variant."""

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
    computed_field,
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.relation.source.humsavar.lines import HumsavarLines


lines = HumsavarLines.row_source()

# The file lays six fields out by position under a prose header; each field is
# the nth run of non-space characters on the line.
rows = lines.where(
    lambda row: regex_capture(
        row.line.alter_rows().drop_null(), value_expression("^(\\S+)")
    )
    .equals("")
    .not_()
)


class HumsavarVariants(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="humsavar_variants",
        contract=Contract(
            definition=Definition(
                grain="one row per missense variant",
                identity=("ft_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the missense variants the file states, one row per variant "
                    "with the protein, the change and the class it states.",
                    limitations=(
                        Limitation(
                            "The fields are read by their position in the line, which "
                            "the file states by a header block rather than by a "
                            "delimiter."
                        ),
                        Limitation(
                            "The disease name the line may state spans a variable "
                            "number of runs and is not read."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one variant, the protein it belongs to and the "
                        "change the file states."
                    ),
                ),
            ),
        ),
    )

    gene_name = computed_field(
        regex_capture(
            rows.shape.line.alter_rows().drop_null(), value_expression("^(\\S+)")
        ),
        definition=FieldDefinition("The protein's gene name."),
        meaning=Omitted,
    )
    accession = computed_field(
        regex_capture(
            rows.shape.line.alter_rows().drop_null(),
            value_expression("^\\S+\\s+(\\S+)"),
        ),
        definition=FieldDefinition("The protein's accession."),
        meaning=Omitted,
    )
    ft_id = computed_field(
        regex_capture(
            rows.shape.line.alter_rows().drop_null(),
            value_expression("^\\S+\\s+\\S+\\s+(VAR_\\d+)"),
        ),
        definition=FieldDefinition("The variant's identifier."),
        meaning=Omitted,
    )
    aa_change = computed_field(
        regex_capture(
            rows.shape.line.alter_rows().drop_null(),
            value_expression("^(?:\\S+\\s+){3}(\\S+)"),
        ),
        definition=FieldDefinition("The amino-acid change."),
        meaning=Omitted,
    )
    category = computed_field(
        regex_capture(
            rows.shape.line.alter_rows().drop_null(),
            value_expression("^(?:\\S+\\s+){4}(\\S+)"),
        ),
        definition=FieldDefinition("The variant class the file states."),
        meaning=Omitted,
    )
    dbsnp = computed_field(
        regex_capture(
            rows.shape.line.alter_rows().drop_null(),
            value_expression("^(?:\\S+\\s+){5}(\\S+)"),
        ),
        definition=FieldDefinition("The reference variant identifier."),
        meaning=Omitted,
    )
