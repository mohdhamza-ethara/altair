from __future__ import annotations
import hashlib
import json
import random
import sys
from collections.abc import Callable, MutableMapping, Sequence
from functools import partial
from pathlib import Path
from typing import TYPE_CHECKING, Any, Concatenate, Literal, ParamSpec, TypedDict, TypeVar, overload
import narwhals.stable.v1 as nw
from narwhals.stable.v1.dependencies import is_pandas_dataframe
from narwhals.stable.v1.typing import IntoDataFrame
from ._importers import import_pyarrow_interchange
from .core import DataFrameLike, sanitize_geo_interface, sanitize_narwhals_dataframe, sanitize_pandas_dataframe, to_eager_narwhals_dataframe
from .plugin_registry import PluginRegistry
if sys.version_info >= (3, 13):
    from typing import Protocol, runtime_checkable
else:
    from typing_extensions import Protocol, runtime_checkable
if TYPE_CHECKING:
    if sys.version_info >= (3, 13):
        from typing import TypeIs
    else:
        from typing_extensions import TypeIs
    from typing import TypeAlias
    import pandas as pd
    import pyarrow as pa

@runtime_checkable
class SupportsGeoInterface(Protocol):
    __geo_interface__: MutableMapping
DataType: TypeAlias = dict[Any, Any] | IntoDataFrame | SupportsGeoInterface | DataFrameLike
TDataType = TypeVar('TDataType', bound=DataType)
TIntoDataFrame = TypeVar('TIntoDataFrame', bound=IntoDataFrame)
VegaLiteDataDict: TypeAlias = dict[str, str | dict[Any, Any] | list[dict[Any, Any]]]
ToValuesReturnType: TypeAlias = dict[str, dict[Any, Any] | list[dict[Any, Any]]]
SampleReturnType = IntoDataFrame | dict[str, Sequence] | None

def is_data_type(obj: Any) -> TypeIs[DataType]:
    pass
P = ParamSpec('P')
R = TypeVar('R', VegaLiteDataDict, Any)
DataTransformerType = Callable[Concatenate[DataType, P], R]

class DataTransformerRegistry(PluginRegistry[DataTransformerType, R]):
    _global_settings = {'consolidate_datasets': True}

    @property
    def consolidate_datasets(self) -> bool:
        pass

    @consolidate_datasets.setter
    def consolidate_datasets(self, value: bool) -> None:
        pass

class MaxRowsError(Exception):
    """Raised when a data model has too many rows."""

    def __init__(self, message: str, /) -> None:
        self.message = message
        super().__init__(self.message)

    @classmethod
    def from_limit_rows(cls, user_rows: int, max_rows: int, /) -> MaxRowsError:
        pass

@overload
def limit_rows(data: None=..., max_rows: int | None=...) -> partial:
    pass

@overload
def limit_rows(data: DataType, max_rows: int | None=...) -> DataType:
    pass

def limit_rows(data: DataType | None=None, max_rows: int | None=5000) -> partial | DataType:
    """
    Raise MaxRowsError if the data model has more than max_rows.

    If max_rows is None, then do not perform any check.
    """
    pass

@overload
def sample(data: None=..., n: int | None=..., frac: float | None=...) -> partial:
    pass

@overload
def sample(data: TIntoDataFrame, n: int | None=..., frac: float | None=...) -> TIntoDataFrame:
    pass

@overload
def sample(data: DataType, n: int | None=..., frac: float | None=...) -> SampleReturnType:
    pass

def sample(data: DataType | None=None, n: int | None=None, frac: float | None=None) -> partial | SampleReturnType:
    """Reduce the size of the data model by sampling without replacement."""
    pass
_FormatType = Literal['csv', 'json']

class _FormatDict(TypedDict):
    type: _FormatType

class _ToFormatReturnUrlDict(TypedDict):
    url: str
    format: _FormatDict

@overload
def to_json(data: None=..., prefix: str=..., extension: str=..., filename: str=..., urlpath: str=...) -> partial:
    pass

@overload
def to_json(data: DataType, prefix: str=..., extension: str=..., filename: str=..., urlpath: str=...) -> _ToFormatReturnUrlDict:
    pass

def to_json(data: DataType | None=None, prefix: str='altair-data', extension: str='json', filename: str='{prefix}-{hash}.{extension}', urlpath: str='') -> partial | _ToFormatReturnUrlDict:
    """Write the data model to a .json file and return a url based data model."""
    pass

@overload
def to_csv(data: None=..., prefix: str=..., extension: str=..., filename: str=..., urlpath: str=...) -> partial:
    pass

@overload
def to_csv(data: dict | pd.DataFrame | DataFrameLike, prefix: str=..., extension: str=..., filename: str=..., urlpath: str=...) -> _ToFormatReturnUrlDict:
    pass

def to_csv(data: dict | pd.DataFrame | DataFrameLike | None=None, prefix: str='altair-data', extension: str='csv', filename: str='{prefix}-{hash}.{extension}', urlpath: str='') -> partial | _ToFormatReturnUrlDict:
    """Write the data model to a .csv file and return a url based data model."""
    pass

def _to_text(data: str, prefix: str, extension: str, filename: str, urlpath: str, format: _FormatDict) -> _ToFormatReturnUrlDict:
    pass

def _to_text_kwds(prefix: str, extension: str, filename: str, urlpath: str, /) -> dict[str, str]:
    pass

def to_values(data: DataType) -> ToValuesReturnType:
    """Replace a DataFrame by a data model with values."""
    pass

def check_data_type(data: DataType) -> None:
    pass

def _compute_data_hash(data_str: str) -> str:
    pass

def _from_geo_interface(data: SupportsGeoInterface) -> dict[str, Any]:
    """
    Sanitize a ``__geo_interface__`` w/ pre-sanitize step for ``pandas`` if needed.

    Introduces an intersection type::

        geo: <subclass of SupportsGeoInterface and DataFrame> | SupportsGeoInterface
    """
    pass

def _data_to_json_string(data: DataType) -> str:
    """Return a JSON string representation of the input data."""
    pass

def _data_to_csv_string(data: DataType) -> str:
    """Return a CSV string representation of the input data."""
    pass

def arrow_table_from_dfi_dataframe(dfi_df: DataFrameLike) -> pa.Table:
    """Convert a DataFrame Interchange Protocol compatible object to an Arrow Table."""
    pass