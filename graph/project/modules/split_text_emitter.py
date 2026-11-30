"""Emit the project's ``split_text`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import EmissionContext, Operand


class SplitTextEmitter:
    """Split a present string on a separator into the array of its parts."""

    operator = "split_text"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 2:
            raise ValueError("split_text requires two arguments")
        return exp.Anonymous(
            this="string_split",
            expressions=[operands[0].sql(), operands[1].sql()],
        )


__all__ = ["SplitTextEmitter"]
