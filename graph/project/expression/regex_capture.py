"""Capture the first group of a regular expression from a text value.

The shipped value vocabulary can split and replace text but cannot extract the
part of a value that a pattern describes, so a source that states a name inside
a labelled list cannot be read by a stage without this operation.

    regex_capture(row.alias, "uniprotkb:\"?([^\"()]+)\"?\\(gene name\\)")
"""

from ekatlas import STR, Selection
from ekatlas.distribution.languages.expressions import (
    ArgumentSpec,
    Operation,
    OperationSpec,
)

REGEX_CAPTURE = OperationSpec(
    name="regex_capture",
    arity=2,
    arguments=(
        ArgumentSpec(expected=STR),
        ArgumentSpec(expected=STR),
    ),
    result_type=STR,
)

regex_capture: Operation[[Selection[str], Selection[str]], str] = Operation(
    REGEX_CAPTURE
)

__all__ = ["REGEX_CAPTURE", "regex_capture"]
