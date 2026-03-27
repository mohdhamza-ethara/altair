from collections.abc import Callable
from typing import Any
from altair.utils import PluginRegistry
VegaLiteCompilerType = Callable[[dict[str, Any]], dict[str, Any]]

class VegaLiteCompilerRegistry(PluginRegistry[VegaLiteCompilerType, dict[str, Any]]):
    pass