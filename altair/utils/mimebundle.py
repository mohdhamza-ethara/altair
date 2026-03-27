from __future__ import annotations
import struct
from typing import TYPE_CHECKING, Any, Literal, cast, overload
from ._importers import import_vl_convert, vl_version_for_vl_convert
from .html import spec_to_html
if TYPE_CHECKING:
    from typing import TypeAlias
MimeBundleFormat: TypeAlias = Literal['html', 'json', 'png', 'svg', 'pdf', 'vega', 'vega-lite']

@overload
def spec_to_mimebundle(spec: dict[str, Any], format: Literal['json', 'vega-lite'], mode: Literal['vega-lite'] | None=..., vega_version: str | None=..., vegaembed_version: str | None=..., vegalite_version: str | None=..., embed_options: dict[str, Any] | None=..., engine: Literal['vl-convert'] | None=..., **kwargs) -> dict[str, dict[str, Any]]:
    pass

@overload
def spec_to_mimebundle(spec: dict[str, Any], format: Literal['html'], mode: Literal['vega-lite'] | None=..., vega_version: str | None=..., vegaembed_version: str | None=..., vegalite_version: str | None=..., embed_options: dict[str, Any] | None=..., engine: Literal['vl-convert'] | None=..., **kwargs) -> dict[str, str]:
    pass

@overload
def spec_to_mimebundle(spec: dict[str, Any], format: Literal['pdf', 'svg', 'vega'], mode: Literal['vega-lite'] | None=..., vega_version: str | None=..., vegaembed_version: str | None=..., vegalite_version: str | None=..., embed_options: dict[str, Any] | None=..., engine: Literal['vl-convert'] | None=..., **kwargs) -> dict[str, Any]:
    pass

@overload
def spec_to_mimebundle(spec: dict[str, Any], format: Literal['png'], mode: Literal['vega-lite'] | None=..., vega_version: str | None=..., vegaembed_version: str | None=..., vegalite_version: str | None=..., embed_options: dict[str, Any] | None=..., engine: Literal['vl-convert'] | None=..., **kwargs) -> tuple[dict[str, Any], dict[str, Any]]:
    pass

def spec_to_mimebundle(spec: dict[str, Any], format: MimeBundleFormat, mode: Literal['vega-lite'] | None=None, vega_version: str | None=None, vegaembed_version: str | None=None, vegalite_version: str | None=None, embed_options: dict[str, Any] | None=None, engine: Literal['vl-convert'] | None=None, **kwargs) -> dict[str, Any] | tuple[dict[str, Any], dict[str, Any]]:
    """
    Convert a vega-lite specification to a mimebundle.

    The mimebundle type is controlled by the ``format`` argument, which can be
    one of the following ['html', 'json', 'png', 'svg', 'pdf', 'vega', 'vega-lite']

    Parameters
    ----------
    spec : dict
        a dictionary representing a vega-lite plot spec
    format : string {'html', 'json', 'png', 'svg', 'pdf', 'vega', 'vega-lite'}
        the file format to be saved.
    mode : string {'vega-lite'}
        The rendering mode.
    vega_version : string
        The version of vega.js to use
    vegaembed_version : string
        The version of vegaembed.js to use
    vegalite_version : string
        The version of vegalite.js to use. Only required if mode=='vega-lite'
    embed_options : dict (optional)
        The vegaEmbed options dictionary. Defaults to the embed options set with
        alt.renderers.set_embed_options().
        (See https://github.com/vega/vega-embed for details)
    engine: string {'vl-convert'}
        the conversion engine to use for 'png', 'svg', 'pdf', and 'vega' formats
    **kwargs :
        Additional arguments will be passed to the generating function

    Returns
    -------
    output : dict
        a mime-bundle representing the image

    Note
    ----
    The png, svg, pdf, and vega outputs require the vl-convert package
    """
    pass

def _spec_to_mimebundle_with_engine(spec: dict, format: Literal['png', 'svg', 'pdf', 'vega'], mode: Literal['vega-lite', 'vega'], format_locale: str | dict | None=None, time_format_locale: str | dict | None=None, **kwargs) -> Any:
    """
    Helper for Vega-Lite to mimebundle conversions that require an engine.

    Parameters
    ----------
    spec : dict
        a dictionary representing a vega-lite plot spec
    format : string {'png', 'svg', 'pdf', 'vega'}
        the format of the mimebundle to be returned
    mode : string {'vega-lite', 'vega'}
        The rendering mode.
    engine: string {'vl-convert'}
        the conversion engine to use
    format_locale : str or dict
        d3-format locale name or dictionary. Defaults to "en-US" for United States English.
        See https://github.com/d3/d3-format/tree/main/locale for available names and example
        definitions.
    time_format_locale : str or dict
        d3-time-format locale name or dictionary. Defaults to "en-US" for United States English.
        See https://github.com/d3/d3-time-format/tree/main/locale for available names and example
        definitions.
    **kwargs :
        Additional arguments will be passed to the conversion function
    """
    pass

def _validate_normalize_engine(engine: Literal['vl-convert'] | None, format: Literal['png', 'svg', 'pdf', 'vega']) -> str:
    """
    Helper to validate and normalize the user-provided engine.

    engine : {None, 'vl-convert'}
        the user-provided engine string
    format : string {'png', 'svg', 'pdf', 'vega'}
        the format of the mimebundle to be returned
    """
    pass

def _pngxy(data):
    """
    Read the (width, height) from a PNG header.

    Taken from IPython.display
    """
    pass

def preprocess_embed_options(embed_options: dict) -> dict:
    """
    Preprocess embed options to a form compatible with Vega Embed.

    Parameters
    ----------
    embed_options : dict
        The embed options dictionary to preprocess.

    Returns
    -------
    embed_opts : dict
        The preprocessed embed options dictionary.
    """
    pass