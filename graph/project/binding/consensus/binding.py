"""Bind the consensus rows to the consensus record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.consensus.node import InteractionConsensusNode
from project.relation.derived.interaction_consensus.relation import (
    InteractionConsensus,
)


consensus = InteractionConsensus.row_source()


consensus_binding = node_binding(
    target=InteractionConsensusNode,
    rows=consensus,
    bind=lambda row: NodeValues(
        build_key=row.left_key.append("::CONSENSUS::").append(row.right_key),
        properties=InteractionConsensusNode(
            supporting_sources=row.supporting_sources,
            inferred=row.inferred,
        ),
    ),
    name="interaction_consensus",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The interaction_consensus relation fulfils the consensus use as one "
                "pair and its support: each row supplies one record, keyed by the "
                "unordered pair, covering every pair at least one source asserts.",
                limitations=(
                    Limitation(
                        "The count is of asserting sources, so a pair two coincident "
                        "sources re-export shows the same support as two independent "
                        "curations."
                    ),
                ),
            ),
            claims=(Claim("One consensus row yields one consensus record."),),
        ),
    ),
)
