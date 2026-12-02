"""Bind the non-coding RNA action rows to the post-transcriptional edge."""

from ekatlas import (
    BindingOptions, Claim, EdgeValues, Limitation, Meaning, Purpose, edge_binding,
    value_expression,
)

from project.graph.molecule.post_transcriptionally_regulates__molecule import (
    PostTranscriptionallyRegulatesEdge,
)
from project.relation.derived.ncrdeath_actions.relation import NcRDeathActions


actions = NcRDeathActions.row_source()


ncrdeath_post_transcriptional_binding = edge_binding(
    target=PostTranscriptionallyRegulatesEdge,
    rows=actions,
    bind=lambda row: EdgeValues(
        build_key=row.mirna_symbol.alter_rows().drop_null()
        .append("::POST_TRANSCRIPTIONALLY_REGULATES::")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.pmid.alter_rows().drop_null())
        .append("::")
        .append(row.action_mode.default_to(""))
        .append("::NcRDeathDB"),
        source_build_key=value_expression("MIRNA:").append(
            row.mirna_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.gene_symbol.alter_rows().drop_null()
        ),
        properties=PostTranscriptionallyRegulatesEdge(
            effect=row.action_mode,
            reference=row.pmid,
        ),
    ),
    name="ncrdeathdb_post_transcriptional",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ncrdeath_actions relation fulfils the "
                "POST_TRANSCRIPTIONALLY_REGULATES use as the link from a non-coding "
                "RNA to a cell-death gene it is reported to act on: each row supplies "
                "one edge, keyed by the RNA, the gene, the reference, the effect and "
                "the source, covering every pair in the organisms the scope names.",
                limitations=(
                    Limitation(
                        "A row whose RNA name or target symbol is absent supplies no "
                        "edge; the edge states no kind of RNA, because the edge carries "
                        "the effect and the reference only."
                    ),
                ),
            ),
            claims=(Claim("One action row produces one edge."),),
        ),
    ),
)
