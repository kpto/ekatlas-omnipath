"""Count the distinct asserting sources behind each unordered pair.

A consensus needs an aggregation the shipped row vocabulary does not offer: a
global count and a group's members, but nothing that turns the members into a
count. This operation is the project's answer for a relation whose rows state
one side, the other side and the source that asserts the pair.

    support = pair_support(rows)

It reads ``left_key``, ``right_key`` and ``asserted_by`` and produces one row per
unordered pair with the number of distinct sources that assert it.
"""

from ekatlas import RelationOperation, RelationOperationSpec, Selection, Shape
from ekatlas.distribution.languages.data.model.internal.dto import RowOperationDTO
from ekatlas.distribution.modules.duckdb import RowSourceEmissionContext


class PairSupport(Shape):
    left_key: Selection[str]
    right_key: Selection[str]
    supporting_sources: Selection[int]


PAIR_SUPPORT = RelationOperationSpec(
    name="pair_support",
    output=PairSupport,
    grain="one_per_group",
)
pair_support = RelationOperation(PAIR_SUPPORT)


class PairSupportEmitter:
    """Emit one row per unordered pair with its distinct asserting sources."""

    node_type = RowOperationDTO

    def emit(
        self,
        plan: RowOperationDTO,
        context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return (
            "SELECT LEAST(left_key, right_key) AS left_key, "
            "GREATEST(left_key, right_key) AS right_key, "
            "COUNT(DISTINCT asserted_by) AS supporting_sources "
            f"FROM {relation} "
            "GROUP BY 1, 2"
        )


__all__ = [
    "PAIR_SUPPORT",
    "PairSupport",
    "PairSupportEmitter",
    "pair_support",
]
