"""Emit the project's ``regex_capture`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import EmissionContext, Operand


class RegexCaptureEmitter:
    """Extract the first capture group of a pattern from a text value."""

    operator = "regex_capture"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 2:
            raise ValueError("regex_capture requires two arguments")
        return exp.Anonymous(
            this="regexp_extract",
            expressions=[operands[0].sql(), operands[1].sql(), exp.Literal.number(1)],
        )


__all__ = ["RegexCaptureEmitter"]
