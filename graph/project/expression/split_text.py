"""Split a delimited text value into the array of its parts.

The shipped value vocabulary joins and appends text but cannot take it apart, so
a source that states a list inside one column cannot be expanded by a stage
without this operation.

    split_text(row.subunits_uniprot_ids, ";")
"""

from ekatlas import Array, ArrayType, STR, Selection
from ekatlas.distribution.languages.expressions import (
    ArgumentSpec,
    Operation,
    OperationSpec,
)

SPLIT_TEXT = OperationSpec(
    name="split_text",
    arity=2,
    arguments=(
        ArgumentSpec(expected=STR),
        ArgumentSpec(expected=STR),
    ),
    result_type=ArrayType(STR),
)

split_text: Operation[[Selection[str], Selection[str]], Array[str]] = Operation(
    SPLIT_TEXT
)

__all__ = ["SPLIT_TEXT", "split_text"]
