from __future__ import annotations
import sys
import threading
import warnings
from typing import TYPE_CHECKING, Literal
if sys.version_info >= (3, 13):
    from warnings import deprecated as _deprecated
else:
    from typing_extensions import deprecated as _deprecated
if TYPE_CHECKING:
    if sys.version_info >= (3, 11):
        from typing import LiteralString
    else:
        from typing_extensions import LiteralString
__all__ = ['AltairDeprecationWarning', 'deprecated', 'deprecated_static_only', 'deprecated_warn']

class AltairDeprecationWarning(DeprecationWarning):
    ...

def _format_message(version: LiteralString, alternative: LiteralString | None, message: LiteralString | None, /) -> LiteralString:
    pass

def deprecated(*, version: LiteralString, alternative: LiteralString | None=None, message: LiteralString | None=None, category: type[AltairDeprecationWarning] | None=AltairDeprecationWarning, stacklevel: int=1):
    """
    Indicate that a class, function or overload is deprecated.

    When this decorator is applied to an object, the type checker
    will generate a diagnostic on usage of the deprecated object.

    Parameters
    ----------
    version
        ``altair`` version the deprecation first appeared.
    alternative
        Suggested replacement class/method/function.
    message
        Additional message appended to ``version``, ``alternative``.
    category
        If the *category* is ``None``, no warning is emitted at runtime.
    stacklevel
        The *stacklevel* determines where the
        warning is emitted. If it is ``1`` (the default), the warning
        is emitted at the direct caller of the deprecated object; if it
        is higher, it is emitted further up the stack.
        Static type checker behavior is not affected by the *category*
        and *stacklevel* arguments.

    References
    ----------
    [PEP 702](https://peps.python.org/pep-0702/)
    """
    pass

def deprecated_warn(message: LiteralString, *, version: LiteralString, alternative: LiteralString | None=None, category: type[AltairDeprecationWarning]=AltairDeprecationWarning, stacklevel: int=2, action: Literal['once'] | None=None) -> None:
    """
    Indicate that the current code path is deprecated.

    This should be used for non-trivial cases *only*. ``@deprecated`` should
    always be preferred as it is recognized by static type checkers.

    Parameters
    ----------
    message
        Explanation of the deprecated behaviour.

        .. note::
            Unlike ``@deprecated``, this is *not* optional.

    version
        ``altair`` version the deprecation first appeared.
    alternative
        Suggested replacement argument/method/function.
    category
        The runtime warning type emitted.
    stacklevel
        How far up the call stack to make this warning appear.
        A value of ``2`` attributes the warning to the caller
        of the code calling ``deprecated_warn()``.

    References
    ----------
    [warnings.warn](https://docs.python.org/3/library/warnings.html#warnings.warn)
    """
    pass
deprecated_static_only = _deprecated
'\nUsing this decorator **exactly as described**, ensures ``message`` is displayed to a static type checker.\n\n**BE CAREFUL USING THIS**.\n\nSee screenshots in `comment`_ for motivation.\n\nEvery use should look like::\n\n    @deprecated_static_only(\n        "Deprecated since `altair=5.5.0`. Use altair.other instead.",\n        category=None,\n    )\n    def old_function(*args): ...\n\nIf a runtime warning is desired, use `@alt.utils.deprecated` instead.\n\nParameters\n----------\nmessage : LiteralString\n    - **Not** a variable\n    - **Not** use placeholders\n    - **Not** use concatenation\n    - **Do not use anything that could be considered dynamic**\n\ncategory : None\n    You **need** to explicitly pass ``None``\n\n.. _comment:\n    https://github.com/vega/altair/pull/3618#issuecomment-2423991968\n---\n'

class _WarningsMonitor:

    def __init__(self) -> None:
        self._warned: dict[LiteralString, Literal[True]] = {}
        self._lock = threading.Lock()

    def __contains__(self, key: LiteralString, /) -> bool:
        with self._lock:
            return key in self._warned

    def hit(self, key: LiteralString, /) -> None:
        pass

    def clear(self) -> None:
        pass
_warnings_monitor = _WarningsMonitor()

def _warn_once(msg: LiteralString, /, *, category: type[AltairDeprecationWarning], stacklevel: int) -> None:
    pass