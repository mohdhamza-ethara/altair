from __future__ import annotations
from pathlib import Path
from typing import TYPE_CHECKING, Final
from altair.utils.mimebundle import spec_to_mimebundle
from altair.vegalite.display import Displayable, HTMLRenderer, RendererRegistry, default_renderer_base, json_renderer_base
from .schema import SCHEMA_VERSION
if TYPE_CHECKING:
    from altair.vegalite.display import DefaultRendererReturnType
VEGALITE_VERSION: Final = SCHEMA_VERSION.lstrip('v')
VEGA_VERSION: Final = '6'
VEGAEMBED_VERSION: Final = '7'
VEGALITE_MIME_TYPE: Final = 'application/vnd.vegalite.v6.json'
VEGA_MIME_TYPE: Final = 'application/vnd.vega.v6.json'
ENTRY_POINT_GROUP: Final = 'altair.vegalite.v6.renderer'
DEFAULT_DISPLAY: Final = f"<VegaLite {VEGALITE_VERSION.split('.')[0]} object>\n\nIf you see this message, it means the renderer has not been properly enabled\nfor the frontend that you are using. For more information, see\nhttps://altair-viz.github.io/user_guide/display_frontends.html#troubleshooting\n"
renderers = RendererRegistry(entry_point_group=ENTRY_POINT_GROUP)
here = str(Path(__file__).parent)

def mimetype_renderer(spec: dict, **metadata) -> DefaultRendererReturnType:
    pass

def json_renderer(spec: dict, **metadata) -> DefaultRendererReturnType:
    pass

def png_renderer(spec: dict, **metadata) -> dict[str, bytes]:
    pass

def svg_renderer(spec: dict, **metadata) -> dict[str, str]:
    pass

def jupyter_renderer(spec: dict, **metadata):
    """Render chart using the JupyterChart Jupyter Widget."""
    pass

def browser_renderer(spec: dict, offline=False, using=None, port=0, **metadata) -> dict[str, str]:
    pass
html_renderer = HTMLRenderer(mode='vega-lite', template='universal', vega_version=VEGA_VERSION, vegaembed_version=VEGAEMBED_VERSION, vegalite_version=VEGALITE_VERSION)
olli_renderer = HTMLRenderer(mode='vega-lite', template='olli', vega_version=VEGA_VERSION, vegaembed_version=VEGAEMBED_VERSION, vegalite_version=VEGALITE_VERSION)
renderers.register('default', html_renderer)
renderers.register('html', html_renderer)
renderers.register('colab', html_renderer)
renderers.register('kaggle', html_renderer)
renderers.register('zeppelin', html_renderer)
renderers.register('mimetype', mimetype_renderer)
renderers.register('jupyterlab', mimetype_renderer)
renderers.register('nteract', mimetype_renderer)
renderers.register('json', json_renderer)
renderers.register('png', png_renderer)
renderers.register('svg', svg_renderer)
renderers.register('jupyter', jupyter_renderer)
renderers.register('browser', browser_renderer)
renderers.register('olli', olli_renderer)
renderers.enable('default')

class VegaLite(Displayable):
    """An IPython/Jupyter display class for rendering VegaLite 6."""
    renderers = renderers
    schema_path = (__name__, 'schema/vega-lite-schema.json')

def vegalite(spec: dict, validate: bool=True) -> None:
    """
    Render and optionally validate a VegaLite 6 spec.

    This will use the currently enabled renderer to render the spec.

    Parameters
    ----------
    spec: dict
        A fully compliant VegaLite 6 spec, with the data portion fully processed.
    validate: bool
        Should the spec be validated against the VegaLite 6 schema?
    """
    pass