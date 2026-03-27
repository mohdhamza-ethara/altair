"""Individual read functions and siuations they support."""
from __future__ import annotations
import sys
from enum import Enum
from functools import partial, wraps
from importlib.util import find_spec
from itertools import chain
from operator import itemgetter
from pathlib import Path
from typing import TYPE_CHECKING, Any, Generic, Literal
from narwhals.stable import v1 as nw
from narwhals.stable.v1.dependencies import get_pandas, get_polars
from altair.datasets._constraints import is_arrow, is_csv, is_json, is_meta, is_not_tabular, is_parquet, is_spatial, is_topo, is_tsv
from altair.datasets._exceptions import AltairDatasetsError
if sys.version_info >= (3, 13):
    from typing import TypeVar
else:
    from typing_extensions import TypeVar
if sys.version_info >= (3, 12):
    from typing import TypeAliasType
else:
    from typing_extensions import TypeAliasType
if TYPE_CHECKING:
    from collections.abc import Callable, Iterable, Iterator, Sequence
    from io import IOBase
    from types import ModuleType
    import pandas as pd
    import polars as pl
    import pyarrow as pa
    from narwhals.stable.v1 import typing as nwt
    from altair.datasets._constraints import Items, MetaIs
__all__ = ['is_available', 'pa_any', 'pd_only', 'pd_pyarrow', 'pl_only', 'read', 'scan']
R = TypeVar('R', bound='nwt.IntoDataFrame | nwt.IntoLazyFrame', covariant=True)
IntoDataFrameT = TypeVar('IntoDataFrameT', bound='nwt.IntoDataFrame')
IntoLazyFrameT = TypeVar('IntoLazyFrameT', bound='nwt.IntoLazyFrame', default=Any)
Read = TypeAliasType('Read', 'BaseImpl[IntoDataFrameT]', type_params=(IntoDataFrameT,))
'An *eager* file read function.'
Scan = TypeAliasType('Scan', 'BaseImpl[IntoLazyFrameT]', type_params=(IntoLazyFrameT,))
'A *lazy* file read function.'

class Skip(Enum):
    """Falsy sentinel."""
    skip = 0

    def __bool__(self) -> Literal[False]:
        return False

    def __repr__(self) -> Literal['<Skip>']:
        return '<Skip>'

class BaseImpl(Generic[R]):
    """
    A function wrapped with dataset support constraints.

    The ``include``, ``exclude`` properties form a `NIMPLY gate`_ (`Material nonimplication`_).

    Examples
    --------
    For some dataset ``D``, we can use ``fn`` if::

        impl: BaseImpl
        impl.include(D) and not impl.exclude(D)


    .. _NIMPLY gate:
        https://en.m.wikipedia.org/wiki/NIMPLY_gate
    .. _Material nonimplication:
        https://en.m.wikipedia.org/wiki/Material_nonimplication#Truth_table
    """
    fn: Callable[..., R]
    'Wrapped read/scan function.'
    include: MetaIs
    'Constraint indicating ``fn`` **supports** reading a dataset.'
    exclude: MetaIs
    'Constraint *subsetting* ``include`` to mark **non-support**.'

    def __init__(self, fn: Callable[..., R], include: MetaIs, exclude: MetaIs | None, kwds: dict[str, Any], /) -> None:
        exclude = exclude or self._exclude_none()
        if not include.isdisjoint(exclude):
            intersection = ', '.join((f'{k}={v!r}' for k, v in include & exclude))
            msg = f'Constraints overlap at: `{intersection}`\ninclude={include!r}\nexclude={exclude!r}'
            raise TypeError(msg)
        object.__setattr__(self, 'fn', partial(fn, **kwds) if kwds else fn)
        object.__setattr__(self, 'include', include)
        object.__setattr__(self, 'exclude', exclude)

    def unwrap_or_skip(self, meta: Items, /) -> Callable[..., R] | type[AltairDatasetsError] | Skip:
        """
        Indicate an action to take for a dataset.

        **Supports** dataset, use this function::

            Callable[..., R]

        Has explicitly marked as **not supported**::

            type[AltairDatasetsError]

        No relevant constraints overlap, safe to check others::

            Skip
        """
        pass

    @classmethod
    def _exclude_none(cls) -> MetaIs:
        """Represents the empty set."""
        pass

    def __setattr__(self, name: str, value: Any):
        msg = f'{type(self).__name__!r} is immutable.\nCould not assign self.{name} = {value}'
        raise TypeError(msg)

    @property
    def _inferred_package(self) -> str:
        pass

    def __repr__(self) -> str:
        tp_name = f'{type(self).__name__}[{self._inferred_package}?]'
        return f'{tp_name}({self})'

    def __str__(self) -> str:
        if isinstance(self.fn, partial):
            fn = _unwrap_partial(self.fn)
            kwds = self.fn.keywords.items()
            fn_repr = f"{fn.__name__}(..., {', '.join((f'{k}={v!r}' for k, v in kwds))})"
        else:
            fn_repr = f'{self.fn.__name__}(...)'
        inc, exc = (self.include, self.exclude)
        return f"{fn_repr}, {(f'include={inc!r}, exclude={exc!r}' if exc else repr(inc))}"

    @property
    def _relevant_columns(self) -> Iterator[str]:
        pass

    @property
    def _include_expr(self) -> nw.Expr:
        pass

    @property
    def _exclude_expr(self) -> nw.Expr:
        pass

def read(fn: Callable[..., IntoDataFrameT], /, include: MetaIs, exclude: MetaIs | None=None, **kwds: Any) -> Read[IntoDataFrameT]:
    pass

def scan(fn: Callable[..., IntoLazyFrameT], /, include: MetaIs, exclude: MetaIs | None=None, **kwds: Any) -> Scan[IntoLazyFrameT]:
    pass

def into_scan(impl: Read[IntoDataFrameT], /) -> Scan[Any]:
    pass

def is_available(pkg_names: str | Iterable[str], *more_pkg_names: str, require_all: bool=True) -> bool:
    """
    Check for importable package(s), without raising on failure.

    Parameters
    ----------
    pkg_names, more_pkg_names
        One or more packages.
    require_all
        * ``True`` every package.
        * ``False`` at least one package.
    """
    pass

def _root_package_name(obj: Any, default: str, /) -> str:
    pass

def _unwrap_partial(fn: Any, /) -> Any:
    pass

def pl_only() -> tuple[Sequence[Read[pl.DataFrame]], Sequence[Scan[pl.LazyFrame]]]:
    pass

def pd_only() -> Sequence[Read[pd.DataFrame]]:
    pass

def pd_pyarrow() -> Sequence[Read[pd.DataFrame]]:
    pass

def pa_any() -> Sequence[Read[pa.Table]]:
    pass

def _pa_read_json_impl() -> Read[pa.Table]:
    """
    Mitigating ``pyarrow``'s `line-delimited`_ JSON requirement.

    .. _line-delimited:
        https://arrow.apache.org/docs/python/json.html#reading-json-files
    """
    pass

def _pd_read_json(ns: ModuleType, /) -> Callable[..., pd.DataFrame]:
    pass

def _pd_read_json_geopandas_impl() -> Read[pd.DataFrame]:
    pass

def _pd_fix_dtypes_nw(df: pd.DataFrame, /, *, dtype_backend: Any=None, **kwds: Any) -> nw.DataFrame[pd.DataFrame]:
    pass

def _pd_read_json_to_arrow(ns: ModuleType, /) -> Callable[..., pa.Table]:
    pass

def _pl_read_json_polars_st_impl() -> Read[pl.DataFrame]:
    pass

def _pl_read_json_polars_st_topo_impl() -> Read[pl.DataFrame]:
    pass

def _pl_read_json_roundtrip(ns: ModuleType, /) -> Callable[..., pl.DataFrame]:
    """
    Try to utilize better date parsing available in `pl.read_csv`_.

    `pl.read_json`_ has few options when compared to `pl.read_csv`_.

    Chaining the two together - *where possible* - is still usually faster than `pandas.read_json`_.

    .. _pl.read_json:
        https://docs.pola.rs/api/python/stable/reference/api/polars.read_json.html
    .. _pl.read_csv:
        https://docs.pola.rs/api/python/stable/reference/api/polars.read_csv.html
    .. _pandas.read_json:
        https://pandas.pydata.org/docs/reference/api/pandas.read_json.html
    """
    pass

def _pl_read_json_roundtrip_to_arrow(ns: ModuleType, /) -> Callable[..., pa.Table]:
    pass

def _stdlib_read_json(source: Path | Any, /) -> Any:
    pass

def _stdlib_read_json_to_arrow(source: Path | Any, /, **kwds: Any) -> pa.Table:
    pass