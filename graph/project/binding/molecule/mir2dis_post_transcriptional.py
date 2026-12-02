"""Bind the disease resource's pairs to the post-transcriptional edge."""

from ekatlas import (
    BindingOptions, Claim, EdgeValues, Limitation, Meaning, NullableType, Purpose,
    STR, edge_binding, value_expression,
)

from project.graph.molecule.post_transcriptionally_regulates__molecule import (
    PostTranscriptionallyRegulatesEdge,
)
from project.relation.derived.mir2dis_actions.relation import Mir2DisActions


actions = Mir2DisActions.row_source()


mir2dis_post_transcriptional_binding = edge_binding(
    target=PostTranscriptionallyRegulatesEdge,
    rows=actions,
    bind=lambda row: EdgeValues(
        build_key=row.mirna_symbol.alter_rows().drop_null()
        .append("::POST_TRANSCRIPTIONALLY_REGULATES::")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.reference.alter_rows().drop_null())
        .append("::MiR2Disease"),
        source_build_key=value_expression("MIRNA:").append(
            row.mirna_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.gene_symbol.alter_rows().drop_null()
        ),
        properties=PostTranscriptionallyRegulatesEdge(
            effect=value_expression(None, logical_type=NullableType(STR)),
            reference=row.reference,
        ),
    ),
    name="mir2dis_post_transcriptional",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The mir2dis_actions relation fulfils the "
                "POST_TRANSCRIPTIONALLY_REGULATES use as the link from a microRNA to a "
                "target it is reported to act on: each row supplies one edge, keyed by "
                "the microRNA, the target, the reference and the source, covering every "
                "pair whose target the resource writes as a symbol.",
                limitations=(
                    Limitation(
                        "The edge carries no effect, because the resource states none; "
                        "its reference is a title rather than an identifier."
                    ),
                ),
            ),
            claims=(Claim("One pair row produces one edge."),),
        ),
    ),
)
