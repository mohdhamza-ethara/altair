"""Utility routines."""
from __future__ import annotations
import itertools
import json
import re
import sys
import traceback
import warnings
from collections.abc import Callable, Iterator, Mapping, MutableMapping
from copy import deepcopy
from itertools import groupby
from operator import itemgetter
from typing import TYPE_CHECKING, Any, Concatenate, Literal, ParamSpec, TypeVar, cast, overload
import jsonschema
import narwhals.stable.v1 as nw
from narwhals.stable.v1.dependencies import is_pandas_dataframe, is_polars_dataframe
from narwhals.stable.v1.typing import IntoDataFrame
from altair.utils.schemapi import SchemaBase, SchemaLike, Undefined
if sys.version_info >= (3, 12):
    from typing import Protocol, TypeAliasType, runtime_checkable
else:
    from typing_extensions import Protocol, TypeAliasType, runtime_checkable
if TYPE_CHECKING:
    import pandas as pd
    from narwhals.stable.v1.typing import IntoExpr
    from altair.utils._dfi_types import DataFrame as DfiDataFrame
    from altair.vegalite.v6.schema._typing import StandardType_T as InferredVegaLiteType
    _PandasDataFrameT = TypeVar('_PandasDataFrameT', bound='pd.DataFrame')
TIntoDataFrame = TypeVar('TIntoDataFrame', bound=IntoDataFrame)
T = TypeVar('T')
P = ParamSpec('P')
R = TypeVar('R')
WrapsFunc = TypeAliasType('WrapsFunc', Callable[..., R], type_params=(R,))
WrappedFunc = TypeAliasType('WrappedFunc', Callable[P, R], type_params=(P, R))
WrapsMethod = TypeAliasType('WrapsMethod', 'Callable[Concatenate[T, ...], R]', type_params=(T, R))
WrappedMethod = TypeAliasType('WrappedMethod', Callable[Concatenate[T, P], R], type_params=(T, P, R))

@runtime_checkable
class DataFrameLike(Protocol):

    def __dataframe__(self, nan_as_null: bool=False, allow_copy: bool=True) -> DfiDataFrame:
        ...
TYPECODE_MAP = {'ordinal': 'O', 'nominal': 'N', 'quantitative': 'Q', 'temporal': 'T', 'geojson': 'G'}
INV_TYPECODE_MAP = {v: k for k, v in TYPECODE_MAP.items()}
AGGREGATES = ['argmax', 'argmin', 'average', 'count', 'distinct', 'max', 'mean', 'median', 'min', 'missing', 'product', 'q1', 'q3', 'ci0', 'ci1', 'stderr', 'stdev', 'stdevp', 'sum', 'valid', 'values', 'variance', 'variancep', 'exponential', 'exponentialb']
WINDOW_AGGREGATES = ['row_number', 'rank', 'dense_rank', 'percent_rank', 'cume_dist', 'ntile', 'lag', 'lead', 'first_value', 'last_value', 'nth_value']
TIMEUNITS = ['year', 'quarter', 'month', 'week', 'day', 'dayofyear', 'date', 'hours', 'minutes', 'seconds', 'milliseconds', 'yearquarter', 'yearquartermonth', 'yearmonth', 'yearmonthdate', 'yearmonthdatehours', 'yearmonthdatehoursminutes', 'yearmonthdatehoursminutesseconds', 'yearweek', 'yearweekday', 'yearweekdayhours', 'yearweekdayhoursminutes', 'yearweekdayhoursminutesseconds', 'yeardayofyear', 'quartermonth', 'monthdate', 'monthdatehours', 'monthdatehoursminutes', 'monthdatehoursminutesseconds', 'weekday', 'weeksdayhours', 'weekdayhours', 'weekdayhoursminutes', 'weekdayhoursminutesseconds', 'dayhours', 'dayhoursminutes', 'dayhoursminutesseconds', 'hoursminutes', 'hoursminutesseconds', 'minutesseconds', 'secondsmilliseconds', 'utcyear', 'utcquarter', 'utcmonth', 'utcweek', 'utcday', 'utcdayofyear', 'utcdate', 'utchours', 'utcminutes', 'utcseconds', 'utcmilliseconds', 'utcyearquarter', 'utcyearquartermonth', 'utcyearmonth', 'utcyearmonthdate', 'utcyearmonthdatehours', 'utcyearmonthdatehoursminutes', 'utcyearmonthdatehoursminutesseconds', 'utcyearweek', 'utcyearweekday', 'utcyearweekdayhours', 'utcyearweekdayhoursminutes', 'utcyearweekdayhoursminutesseconds', 'utcyeardayofyear', 'utcquartermonth', 'utcmonthdate', 'utcmonthdatehours', 'utcmonthdatehoursminutes', 'utcmonthdatehoursminutesseconds', 'utcweekday', 'utcweekdayhours', 'utcweekdayhoursminutes', 'utcweekdayhoursminutesseconds', 'utcdayhours', 'utcdayhoursminutes', 'utcdayhoursminutesseconds', 'utchoursminutes', 'utchoursminutesseconds', 'utcminutesseconds', 'utcsecondsmilliseconds']
VALID_TYPECODES = list(itertools.chain(iter(TYPECODE_MAP), iter(INV_TYPECODE_MAP)))
SHORTHAND_UNITS = {'field': '(?P<field>.*)', 'type': '(?P<type>{})'.format('|'.join(VALID_TYPECODES)), 'agg_count': '(?P<aggregate>count)', 'op_count': '(?P<op>count)', 'aggregate': '(?P<aggregate>{})'.format('|'.join(AGGREGATES)), 'window_op': '(?P<op>{})'.format('|'.join(AGGREGATES + WINDOW_AGGREGATES)), 'timeUnit': '(?P<timeUnit>{})'.format('|'.join(TIMEUNITS))}
SHORTHAND_KEYS: frozenset[Literal['field', 'aggregate', 'type', 'timeUnit']] = frozenset(('field', 'aggregate', 'type', 'timeUnit'))

def infer_vegalite_type_for_pandas(data: Any) -> InferredVegaLiteType | tuple[InferredVegaLiteType, list[Any]]:
    """
    From an array-like input, infer the correct vega typecode.

    ('ordinal', 'nominal', 'quantitative', or 'temporal').

    Parameters
    ----------
    data: Any
    """
    pass

def merge_props_geom(feat: dict[str, Any]) -> dict[str, Any]:
    """
    Merge properties with geometry.

    * Overwrites 'type' and 'geometry' entries if existing.
    """
    pass

def sanitize_geo_interface(geo: MutableMapping[Any, Any]) -> dict[str, Any]:
    """
    Sanitize a geo_interface to prepare it for serialization.

    * Make a copy
    * Convert type array or _Array to list
    * Convert tuples to lists (using json.loads/dumps)
    * Merge properties with geometry
    """
    pass

def numpy_is_subtype(dtype: Any, subtype: Any) -> bool:
    pass

def sanitize_pandas_dataframe(df: _PandasDataFrameT) -> _PandasDataFrameT:
    """
    Sanitize a DataFrame to prepare it for serialization.

    * Make a copy
    * Convert RangeIndex columns to strings
    * Raise ValueError if column names are not strings
    * Raise ValueError if it has a hierarchical index.
    * Convert categoricals to strings.
    * Convert np.bool_ dtypes to Python bool objects
    * Convert np.int dtypes to Python int objects
    * Convert floats to objects and replace NaNs/infs with None.
    * Convert DateTime dtypes into appropriate string representations
    * Convert Nullable integers to objects and replace NaN with None
    * Convert Nullable boolean to objects and replace NaN with None
    * convert dedicated string column to objects and replace NaN with None
    * Raise a ValueError for TimeDelta dtypes
    """
    pass

def sanitize_narwhals_dataframe(data: nw.DataFrame[TIntoDataFrame]) -> nw.DataFrame[TIntoDataFrame]:
    """Sanitize narwhals.DataFrame for JSON serialization."""
    pass

def to_eager_narwhals_dataframe(data: IntoDataFrame) -> nw.DataFrame[Any]:
    """
    Wrap `data` in `narwhals.DataFrame`.

    If `data` is not supported by Narwhals, but it is convertible
    to a PyArrow table, then first convert to a PyArrow Table,
    and then wrap in `narwhals.DataFrame`.
    """
    pass

def parse_shorthand(shorthand: dict[str, Any] | str, data: IntoDataFrame | None=None, parse_aggregates: bool=True, parse_window_ops: bool=False, parse_timeunits: bool=True, parse_types: bool=True) -> dict[str, Any]:
    """
    General tool to parse shorthand values.

    These are of the form:

    - "col_name"
    - "col_name:O"
    - "average(col_name)"
    - "average(col_name):O"

    Optionally, a dataframe may be supplied, from which the type
    will be inferred if not specified in the shorthand.

    Parameters
    ----------
    shorthand : dict or string
        The shorthand representation to be parsed
    data : DataFrame, optional
        If specified and of type DataFrame, then use these values to infer the
        column type if not provided by the shorthand.
    parse_aggregates : boolean
        If True (default), then parse aggregate functions within the shorthand.
    parse_window_ops : boolean
        If True then parse window operations within the shorthand (default:False)
    parse_timeunits : boolean
        If True (default), then parse timeUnits from within the shorthand
    parse_types : boolean
        If True (default), then parse typecodes within the shorthand

    Returns
    -------
    attrs : dict
        a dictionary of attributes extracted from the shorthand

    Examples
    --------
    >>> import pandas as pd
    >>> data = pd.DataFrame({"foo": ["A", "B", "A", "B"], "bar": [1, 2, 3, 4]})

    >>> parse_shorthand("name") == {"field": "name"}
    True

    >>> parse_shorthand("name:Q") == {"field": "name", "type": "quantitative"}
    True

    >>> parse_shorthand("average(col)") == {"aggregate": "average", "field": "col"}
    True

    >>> parse_shorthand("foo:O") == {"field": "foo", "type": "ordinal"}
    True

    >>> parse_shorthand("min(foo):Q") == {
    ...     "aggregate": "min",
    ...     "field": "foo",
    ...     "type": "quantitative",
    ... }
    True

    >>> parse_shorthand("month(col)") == {
    ...     "field": "col",
    ...     "timeUnit": "month",
    ...     "type": "temporal",
    ... }
    True

    >>> parse_shorthand("year(col):O") == {
    ...     "field": "col",
    ...     "timeUnit": "year",
    ...     "type": "ordinal",
    ... }
    True

    >>> parse_shorthand("foo", data) == {"field": "foo", "type": "nominal"}
    True

    >>> parse_shorthand("bar", data) == {"field": "bar", "type": "quantitative"}
    True

    >>> parse_shorthand("bar:O", data) == {"field": "bar", "type": "ordinal"}
    True

    >>> parse_shorthand("sum(bar)", data) == {
    ...     "aggregate": "sum",
    ...     "field": "bar",
    ...     "type": "quantitative",
    ... }
    True

    >>> parse_shorthand("count()", data) == {
    ...     "aggregate": "count",
    ...     "type": "quantitative",
    ... }
    True
    """
    pass

def infer_vegalite_type_for_narwhals(column: nw.Series) -> InferredVegaLiteType | tuple[InferredVegaLiteType, list]:
    pass

def _wrap_and_copy_doc(tp: Callable[..., Any], cb: Callable[..., Any]) -> None:
    """
    Raises when no doc was found.

    Notes
    -----
    - Reference to ``tp`` is stored in ``cb.__wrapped__``.
    - The doc for ``cb`` will have a ``.rst`` link added, referring  to ``tp``.
    """
    pass

class _MethodSignatureCopier(Protocol[P]):

    def __call__(self, cb: WrapsMethod[T, R], /) -> WrappedMethod[T, P, R]:
        ...

def use_signature(tp: Callable[P, Any], /) -> _MethodSignatureCopier[P]:
    """
    Use the signature and doc of ``tp`` for the decorated method ``cb``.

    Returns
    -------
    A decorator that copies the doc and static typing signature from ``tp`` to ``cb``.
    """
    pass

class _FunctionSignatureCopier(Protocol[P]):

    def __call__(self, cb: Callable[..., R], /) -> Callable[P, R]:
        ...

def use_signature_func(tp: Callable[P, Any], /) -> _FunctionSignatureCopier[P]:
    """
    Use the signature and doc of ``tp`` for the decorated function ``cb``.

    Returns
    -------
    A decorator that copies the doc and static typing signature from ``tp`` to ``cb``.
    """
    pass

@overload
def update_nested(original: MutableMapping[Any, Any], update: Mapping[Any, Any], copy: Literal[False]=...) -> MutableMapping[Any, Any]:
    pass

@overload
def update_nested(original: Mapping[Any, Any], update: Mapping[Any, Any], copy: Literal[True]) -> MutableMapping[Any, Any]:
    pass

def update_nested(original: Any, update: Mapping[Any, Any], copy: bool=False) -> MutableMapping[Any, Any]:
    """
    Update nested dictionaries.

    Parameters
    ----------
    original : MutableMapping
        the original (nested) dictionary, which will be updated in-place
    update : Mapping
        the nested dictionary of updates
    copy : bool, default False
        if True, then copy the original dictionary rather than modifying it

    Returns
    -------
    original : MutableMapping
        a reference to the (modified) original dict

    Examples
    --------
    >>> original = {"x": {"b": 2, "c": 4}}
    >>> update = {"x": {"b": 5, "d": 6}, "y": 40}
    >>> update_nested(original, update)  # doctest: +SKIP
    {'x': {'b': 5, 'c': 4, 'd': 6}, 'y': 40}
    >>> original  # doctest: +SKIP
    {'x': {'b': 5, 'c': 4, 'd': 6}, 'y': 40}
    """
    pass

def display_traceback(in_ipython: bool=True):
    pass
_ChannelType = Literal['field', 'datum', 'value']
_CHANNEL_CACHE: _ChannelCache
'Singleton `_ChannelCache` instance.\n\nInitialized on first use.\n'

class _ChannelCache:
    channel_to_name: dict[type[SchemaBase], str]
    name_to_channel: dict[str, dict[_ChannelType, type[SchemaBase]]]

    @classmethod
    def from_cache(cls) -> _ChannelCache:
        pass

    def get_encoding(self, tp: type[Any], /) -> str:
        pass

    def _wrap_in_channel(self, obj: Any, encoding: str, /):
        pass

    def infer_encoding_types(self, kwargs: dict[str, Any], /):
        pass

def _init_channel_to_name():
    """
    Construct a dictionary of channel type to encoding name.

    Note
    ----
    The return type is not expressible using annotations, but is used
    internally by `mypy`/`pyright` and avoids the need for type ignores.

    Returns
    -------
        mapping: dict[type[`<subclass of FieldChannelMixin and SchemaBase>`] | type[`<subclass of ValueChannelMixin and SchemaBase>`] | type[`<subclass of DatumChannelMixin and SchemaBase>`], str]
    """
    pass

def _invert_group_channels(m: dict[type[SchemaBase], str], /) -> dict[str, dict[_ChannelType, type[SchemaBase]]]:
    """Grouped inverted index for `_ChannelCache.channel_to_name`."""
    pass

def infer_encoding_types(args: tuple[Any, ...], kwargs: dict[str, Any]):
    """
    Infer typed keyword arguments for args and kwargs.

    Parameters
    ----------
    args : Sequence
        Sequence of function args
    kwargs : MutableMapping
        Dict of function kwargs

    Returns
    -------
    kwargs : dict
        All args and kwargs in a single dict, with keys and types
        based on the channels mapping.
    """
    pass