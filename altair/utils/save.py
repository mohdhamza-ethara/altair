from __future__ import annotations
import json
import pathlib
import warnings
from typing import IO, TYPE_CHECKING, Any, Literal
from altair.utils._vegafusion_data import using_vegafusion
from altair.utils.deprecation import deprecated_warn
from altair.vegalite.v6.data import data_transformers
from .mimebundle import spec_to_mimebundle
if TYPE_CHECKING:
    from pathlib import Path

def write_file_or_filename(fp: str | Path | IO[Any], content: str | bytes, mode: str='w', encoding: str | None=None) -> None:
    """Write content to fp, whether fp is a string, a pathlib Path or a file-like object."""
    pass

def set_inspect_format_argument(format: str | None, fp: str | Path | IO[Any], inline: bool) -> str:
    """Inspect the format argument in the save function."""
    pass

def set_inspect_mode_argument(mode: Literal['vega-lite'] | None, embed_options: dict[str, Any], spec: dict[str, Any], vegalite_version: str | None) -> Literal['vega-lite']:
    """Inspect the mode argument in the save function."""
    pass

def _save_mimebundle_format(spec: dict[str, Any], format: Literal['html', 'png', 'svg', 'pdf', 'vega'], fp: str | Path | IO[Any], inner_mode: Literal['vega-lite'], vega_version: str | None, vegalite_version: str | None, vegaembed_version: str | None, embed_options: dict[str, Any] | None, json_kwds: dict[str, Any], encoding: str, scale_factor: float, engine: Literal['vl-convert'] | None, inline: bool, **kwargs: Any) -> None:
    """Save chart using spec_to_mimebundle for formats that require it."""
    pass

def save(chart, fp: str | Path | IO[Any], vega_version: str | None, vegaembed_version: str | None, format: Literal['json', 'html', 'png', 'svg', 'pdf', 'vega'] | None=None, mode: Literal['vega-lite'] | None=None, vegalite_version: str | None=None, embed_options: dict[str, Any] | None=None, json_kwds: dict[str, Any] | None=None, scale_factor: float=1, engine: Literal['vl-convert'] | None=None, inline: bool=False, **kwargs) -> None:
    """
    Save a chart to file in a variety of formats.

    Supported formats are [json, html, png, svg, pdf, vega]

    Parameters
    ----------
    chart : alt.Chart
        the chart instance to save
    fp : string filename, pathlib.Path or file-like object
        file to which to write the chart.
    format : string (optional)
        the format to write: one of ['json', 'html', 'png', 'svg', 'pdf', 'vega'].
        If not specified, the format will be determined from the filename.
    mode : string (optional)
        Must be 'vega-lite'. If not specified, then infer the mode from
        the '$schema' property of the spec, or the ``opt`` dictionary.
        If it's not specified in either of those places, then use 'vega-lite'.
    vega_version : string (optional)
        For html output, the version of vega.js to use
    vegalite_version : string (optional)
        For html output, the version of vegalite.js to use
    vegaembed_version : string (optional)
        For html output, the version of vegaembed.js to use
    embed_options : dict (optional)
        The vegaEmbed options dictionary. Default is {}
        (See https://github.com/vega/vega-embed for details)
    json_kwds : dict (optional)
        Additional keyword arguments are passed to the output method
        associated with the specified format.
    scale_factor : float (optional)
        scale_factor to use to change size/resolution of png or svg output
    engine: string {'vl-convert'}
        the conversion engine to use for 'png', 'svg', 'pdf', and 'vega' formats
    inline: bool (optional)
        If False (default), the required JavaScript libraries are loaded
        from a CDN location in the resulting html file.
        If True, the required JavaScript libraries are inlined into the resulting
        html file so that it will work without an internet connection.
        The vl-convert-python package is required if True.
    **kwargs :
        additional kwargs passed to spec_to_mimebundle.
    """
    pass