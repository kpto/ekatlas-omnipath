"""Upper-case a text value.

A source states its identifier namespaces in lower case while the graph keys
molecules by an upper-case system name, so the value vocabulary needs one
operation that changes case and nothing else.

    upper(row.namespace)
"""

from ekatlas import STR, Selection
from ekatlas.distribution.languages.expressions import (
    ArgumentSpec,
    Operation,
    OperationSpec,
)

UPPER = OperationSpec(
    name="upper",
    arity=1,
    arguments=(ArgumentSpec(expected=STR),),
    result_type=STR,
)

upper: Operation[[Selection[str]], str] = Operation(UPPER)

__all__ = ["UPPER", "upper"]
