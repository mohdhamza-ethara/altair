from __future__ import annotations
import uuid
from importlib.metadata import version as importlib_version
from typing import TYPE_CHECKING, Any, Final, TypedDict, overload
from weakref import WeakValueDictionary
from narwhals.stable.v1.dependencies import is_into_dataframe
from packaging.version import Version
from altair.utils._importers import import_vegafusion
from altair.utils.core import DataFrameLike
from altair.utils.data import DataType, MaxRowsError, SupportsGeoInterface, ToValuesReturnType
from altair.vegalite.data import default_data_transformer
if TYPE_CHECKING:
    import sys
    from collections.abc import Callable, MutableMapping
    from narwhals.stable.v1.typing import IntoDataFrame
    from vegafusion.runtime import ChartState
    if sys.version_info >= (3, 13):
        from typing import TypeIs
    else:
        from typing_extensions import TypeIs
extracted_inline_tables: MutableMapping[str, DataFrameLike] = WeakValueDictionary()
VEGAFUSION_PREFIX: Final = 'vegafusion+dataset://'
try:
    VEGAFUSION_VERSION: Version | None = Version(importlib_version('vegafusion'))
except ImportError:
    VEGAFUSION_VERSION = None
if VEGAFUSION_VERSION and Version('2.0.0a0') <= VEGAFUSION_VERSION:

    def is_supported_by_vf(data: Any) -> TypeIs[DataFrameLike]:
        pass
else:

    def is_supported_by_vf(data: Any) -> TypeIs[DataFrameLike]:
        pass

class _ToVegaFusionReturnUrlDict(TypedDict):
    url: str
_VegaFusionReturnType = _ToVegaFusionReturnUrlDict | ToValuesReturnType

@overload
def vegafusion_data_transformer(data: None=..., max_rows: int=...) -> Callable[..., Any]:
    pass

@overload
def vegafusion_data_transformer(data: DataFrameLike, max_rows: int=...) -> ToValuesReturnType:
    pass

@overload
def vegafusion_data_transformer(data: dict | IntoDataFrame | SupportsGeoInterface, max_rows: int=...) -> _VegaFusionReturnType:
    pass

def vegafusion_data_transformer(data: DataType | None=None, max_rows: int=100000) -> Callable[..., Any] | _VegaFusionReturnType:
    """VegaFusion Data Transformer."""
    pass

def get_inline_table_names(vega_spec: dict[str, Any]) -> set[str]:
    """
    Get a set of the inline datasets names in the provided Vega spec.

    Inline datasets are encoded as URLs that start with the table://
    prefix.

    Parameters
    ----------
    vega_spec: dict
        A Vega specification dict

    Returns
    -------
    set of str
        Set of the names of the inline datasets that are referenced
        in the specification.

    Examples
    --------
    >>> spec = {
    ...     "data": [
    ...         {"name": "foo", "url": "https://path/to/file.csv"},
    ...         {"name": "bar", "url": "vegafusion+dataset://inline_dataset_123"},
    ...     ]
    ... }
    >>> get_inline_table_names(spec)
    {'inline_dataset_123'}
    """
    pass

def get_inline_tables(vega_spec: dict[str, Any]) -> dict[str, DataFrameLike]:
    """
    Get the inline tables referenced by a Vega specification.

    Note: This function should only be called on a Vega spec that corresponds
    to a chart that was processed by the vegafusion_data_transformer.
    Furthermore, this function may only be called once per spec because
    the returned dataframes are deleted from internal storage.

    Parameters
    ----------
    vega_spec: dict
        A Vega specification dict

    Returns
    -------
    dict from str to dataframe
        dict from inline dataset name to dataframe object
    """
    pass

def compile_to_vegafusion_chart_state(vegalite_spec: dict[str, Any], local_tz: str) -> ChartState:
    """
    Compile a Vega-Lite spec to a VegaFusion ChartState.

    Note: This function should only be called on a Vega-Lite spec
    that was generated with the "vegafusion" data transformer enabled.
    In particular, this spec may contain references to extract datasets
    using table:// prefixed URLs.

    Parameters
    ----------
    vegalite_spec: dict
        A Vega-Lite spec that was generated from an Altair chart with
        the "vegafusion" data transformer enabled
    local_tz: str
        Local timezone name (e.g. 'America/New_York')

    Returns
    -------
    ChartState
        A VegaFusion ChartState object
    """
    pass

def compile_with_vegafusion(vegalite_spec: dict[str, Any]) -> dict[str, Any]:
    """
    Compile a Vega-Lite spec to Vega and pre-transform with VegaFusion.

    Note: This function should only be called on a Vega-Lite spec
    that was generated with the "vegafusion" data transformer enabled.
    In particular, this spec may contain references to extract datasets
    using table:// prefixed URLs.

    Parameters
    ----------
    vegalite_spec: dict
        A Vega-Lite spec that was generated from an Altair chart with
        the "vegafusion" data transformer enabled

    Returns
    -------
    dict
        A Vega spec that has been pre-transformed by VegaFusion
    """
    pass

def handle_row_limit_exceeded(row_limit: int | None, warnings: list):
    pass

def using_vegafusion() -> bool:
    """Check whether the vegafusion data transformer is enabled."""
    pass