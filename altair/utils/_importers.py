from __future__ import annotations
from importlib.metadata import version as importlib_version
from typing import TYPE_CHECKING
from packaging.version import Version
from altair.utils.schemapi import VERSIONS
if TYPE_CHECKING:
    from types import ModuleType

def import_vegafusion() -> ModuleType:
    pass

def import_vl_convert() -> ModuleType:
    pass

def vl_version_for_vl_convert() -> str:
    pass

def import_pyarrow_interchange() -> ModuleType:
    pass

def pyarrow_available() -> bool:
    pass