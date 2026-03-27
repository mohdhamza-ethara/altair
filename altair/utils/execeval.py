from __future__ import annotations
import ast
import sys
from typing import TYPE_CHECKING, Any, Literal, overload
if TYPE_CHECKING:
    from collections.abc import Callable
    from os import PathLike
    if sys.version_info >= (3, 11):
        from typing import Self
    else:
        from typing_extensions import Self

class _CatchDisplay:
    """Class to temporarily catch sys.displayhook."""

    def __init__(self) -> None:
        self.output: Any | None = None

    def __enter__(self) -> Self:
        self.old_hook: Callable[[object], Any] = sys.displayhook
        sys.displayhook = self
        return self

    def __exit__(self, type, value, traceback) -> Literal[False]:
        sys.displayhook = self.old_hook
        return False

    def __call__(self, output: Any) -> None:
        self.output = output

@overload
def eval_block(code: str | Any, namespace: dict[str, Any] | None=..., filename: str | bytes | PathLike[Any]=..., *, strict: Literal[False]=...) -> Any | None:
    pass

@overload
def eval_block(code: str | Any, namespace: dict[str, Any] | None=..., filename: str | bytes | PathLike[Any]=..., *, strict: Literal[True]) -> Any:
    pass

def eval_block(code: str | Any, namespace: dict[str, Any] | None=None, filename: str | bytes | PathLike[Any]='<string>', *, strict: bool=False) -> Any | None:
    """
    Execute a multi-line block of code in the given namespace.

    If the final statement in the code is an expression, return
    the result of the expression.

    If ``strict``, raise a ``TypeError`` when the return value would be ``None``.
    """
    pass