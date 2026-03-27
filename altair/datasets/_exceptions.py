from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from collections.abc import Sequence
    from altair.datasets._reader import _Backend
    from altair.datasets._typing import Metadata

class AltairDatasetsError(Exception):

    @classmethod
    def from_url(cls, meta: Metadata, /) -> AltairDatasetsError:
        pass

    @classmethod
    def from_tabular(cls, meta: Metadata, backend_name: str, /) -> AltairDatasetsError:
        pass

    @classmethod
    def from_priority(cls, priority: Sequence[_Backend], /) -> AltairDatasetsError:
        pass

def module_not_found(backend_name: str, reqs: Sequence[str], missing: str) -> ModuleNotFoundError:
    pass

def _failed_url(meta: Metadata, /) -> str:
    pass

def _failed_tabular(meta: Metadata, /) -> str:
    pass

def _why(what: str, backend_name: str, /) -> str:
    pass

def _suggest_url(meta: Metadata, *install_other: str) -> str:
    pass

def _implementation_not_found(meta: Metadata, /) -> str:
    """Search finished without finding a *declared* incompatibility."""
    pass