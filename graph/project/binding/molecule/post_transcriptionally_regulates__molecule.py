"""Bind the microRNA-target rows to the post-transcriptional edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.post_transcriptionally_regulates__molecule import (
    PostTranscriptionallyRegulatesEdge,
)
from project.relation.derived.microrna_targets.relation import MicroRnaTargets


targets = MicroRnaTargets.row_source()


post_transcriptional_binding = edge_binding(
    target=PostTranscriptionallyRegulatesEdge,
    rows=targets,
    bind=lambda row: EdgeValues(
        build_key=row.mirna_symbol.alter_rows()
        .drop_null()
        .append("::POST_TRANSCRIPTIONALLY_REGULATES::")
        .append(row.gene_symbol.alter_rows().drop_null())
        .append("::")
        .append(row.pmid.alter_rows().drop_null())
        .append("::")
        .append(row.action_mode.default_to("")),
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
    name="mirdeathdb_post_transcriptional",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The microrna_targets relation fulfils the "
                "POST_TRANSCRIPTIONALLY_REGULATES use as the link from a microRNA to a "
                "molecule it is reported to act on: each row supplies one edge, keyed "
                "by the microRNA, the target, the reference and the reported effect, "
                "covering every pair in "
                "the organisms the scope names and carrying the reported effect and "
                "the reference.",
                limitations=(
                    Limitation(
                        "A row whose microRNA name or target symbol is absent supplies "
                        "no edge; the same pair reported twice in one publication "
                        "supplies one edge."
                    ),
                ),
            ),
            claims=(Claim("One microRNA-target row produces one edge."),),
        ),
    ),
)
