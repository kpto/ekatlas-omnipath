"""Emit the project's ``upper`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import EmissionContext, Operand


class UpperEmitter:
    """Upper-case a text value."""

    operator = "upper"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 1:
            raise ValueError("upper requires one argument")
        return exp.Anonymous(this="upper", expressions=[operands[0].sql()])


__all__ = ["UpperEmitter"]
