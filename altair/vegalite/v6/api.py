from __future__ import annotations
import functools
import hashlib
import io
import itertools
import json
import operator
import sys
import typing as t
import warnings
from collections.abc import Mapping, Sequence
from copy import deepcopy as _deepcopy
from typing import TYPE_CHECKING, Any, Literal, TypeAlias, TypeVar, Union, overload
import jsonschema
import narwhals.stable.v1 as nw
from altair import theme, utils
from altair.expr import core as _expr_core
from altair.utils import Optional, SchemaBase, Undefined
from altair.utils._vegafusion_data import compile_with_vegafusion as _compile_with_vegafusion
from altair.utils._vegafusion_data import using_vegafusion as _using_vegafusion
from altair.utils.data import DataType
from altair.utils.data import is_data_type as _is_data_type
from altair.utils.schemapi import ConditionLike, _TypeMap
from .compiler import vegalite_compilers
from .data import data_transformers
from .display import VEGA_VERSION, VEGAEMBED_VERSION, VEGALITE_VERSION, renderers
from .schema import SCHEMA_URL, channels, core, mixins
from .schema._typing import Map, PrimitiveValue_T, SingleDefUnitChannel_T, Temporal
from .schema.core import SelectionParameter, TopLevelSelectionParameter, VariableParameter
if sys.version_info >= (3, 15):
    from typing import TypedDict
else:
    from typing_extensions import TypedDict
if sys.version_info >= (3, 12):
    from typing import Protocol, TypeAliasType, runtime_checkable
else:
    from typing_extensions import Protocol, TypeAliasType, runtime_checkable
if sys.version_info >= (3, 11):
    from typing import LiteralString
else:
    from typing_extensions import LiteralString
if TYPE_CHECKING:
    from collections.abc import Iterable, Iterator
    from pathlib import Path
    from typing import IO
    from altair.utils.core import DataFrameLike
    from .schema.core import SelectionParameter, TopLevelSelectionParameter, VariableParameter
    if sys.version_info >= (3, 13):
        from typing import Required, TypeIs
    else:
        from typing_extensions import Required, TypeIs
    if sys.version_info >= (3, 11):
        from typing import Never, Self
    else:
        from typing_extensions import Never, Self
    from altair.expr.core import BinaryExpression, Expression, GetAttrExpression, GetItemExpression, IntoExpression
    from altair.utils.display import MimeBundleType
    from .schema._config import BrushConfigKwds, DerivedStreamKwds, MergedStreamKwds
    from .schema._typing import AggregateOp_T, AutosizeType_T, ColorName_T, CompositeMark_T, ImputeMethod_T, LayoutAlign_T, Mark_T, MultiTimeUnit_T, OneOrSeq, ProjectionType_T, ResolveMode_T, SelectionResolution_T, SelectionType_T, SingleTimeUnit_T, StackOffset_T
    from .schema.channels import Column, Facet, Row
    from .schema.core import AggregatedFieldDef, AggregateOp, AnyMark, BindCheckbox, Binding, BindInput, BindRadioSelect, BindRange, BinParams, BrushConfig, DateTime, Expr, ExprRef, FacetedEncoding, FacetFieldDef, FieldName, GraticuleGenerator, ImputeMethod, ImputeSequence, InlineData, InlineDataset, IntervalSelectionConfig, JoinAggregateFieldDef, LookupSelection, NamedData, ParameterName, PointSelectionConfig, PredicateComposition, ProjectionType, RepeatMapping, RepeatRef, SequenceGenerator, SortField, SphereGenerator, Step, TimeUnit, Transform, UrlData, Vector2number, Vector2Vector2number, Vector3number, WindowFieldDef
from .schema.core import LayerRepeatMapping
__all__ = ['TOPLEVEL_ONLY_KEYS', 'Bin', 'ChainedWhen', 'Chart', 'ChartDataType', 'ConcatChart', 'DataType', 'FacetChart', 'FacetMapping', 'HConcatChart', 'Impute', 'LayerChart', 'LookupData', 'Parameter', 'ParameterExpression', 'RepeatChart', 'SelectionExpression', 'SelectionPredicateComposition', 'Then', 'Title', 'TopLevelMixin', 'VConcatChart', 'When', 'binding', 'binding_checkbox', 'binding_radio', 'binding_range', 'binding_select', 'check_fields_and_encodings', 'concat', 'condition', 'graticule', 'hconcat', 'layer', 'mixins', 'param', 'repeat', 'selection', 'selection_interval', 'selection_multi', 'selection_point', 'selection_single', 'sequence', 'sphere', 'topo_feature', 'value', 'vconcat', 'when']
ChartDataType: TypeAlias = Optional[DataType | core.Data | str | core.Generator]
_TSchemaBase = TypeVar('_TSchemaBase', bound=SchemaBase)

def _dataset_name(values: dict[str, Any] | list[str] | InlineDataset) -> str:
    """
    Generate a unique hash of the data.

    Parameters
    ----------
    values : list, dict, core.InlineDataset
        A representation of data values.

    Returns
    -------
    name : string
        A unique name generated from the hash of the values.
    """
    pass

def _consolidate_data(data: ChartDataType | UrlData, context: dict[str, Any]) -> ChartDataType | NamedData | InlineData | UrlData:
    """
    If data is specified inline, then move it to context['datasets'].

    This function will modify context in-place, and return a new version of data
    """
    pass

def _prepare_data(data: ChartDataType, context: dict[str, Any] | None=None) -> ChartDataType | NamedData | InlineData | UrlData | Any:
    """
    Convert input data to data for use within schema.

    Parameters
    ----------
    data :
        The input dataset in the form of a DataFrame, dictionary, altair data
        object, or other type that is recognized by the data transformers.
    context : dict (optional)
        The to_dict context in which the data is being prepared. This is used
        to keep track of information that needs to be passed up and down the
        recursive serialization routine, such as global named datasets.
    """
    pass
Bin = core.BinParams
Impute = core.ImputeParams
Title = core.TitleParams

class LookupData(core.LookupData):

    @utils.use_signature(core.LookupData)
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)

    def to_dict(self, *args: Any, **kwargs: Any) -> dict[str, Any]:
        """Convert the chart to a dictionary suitable for JSON export."""
        pass

class FacetMapping(core.FacetMapping):
    """
    FacetMapping schema wrapper.

    Parameters
    ----------
    column : str, :class:`FacetFieldDef`, :class:`Column`
        A field definition for the horizontal facet of trellis plots.
    row : str, :class:`FacetFieldDef`, :class:`Row`
        A field definition for the vertical facet of trellis plots.
    """
    _class_is_valid_at_instantiation = False

    def __init__(self, column: Optional[str | FacetFieldDef | Column]=Undefined, row: Optional[str | FacetFieldDef | Row]=Undefined, **kwargs: Any) -> None:
        super().__init__(column=column, row=row, **kwargs)

    def to_dict(self, *args: Any, **kwargs: Any) -> dict[str, Any]:
        pass
core.FacetedEncoding._class_is_valid_at_instantiation = False
TOPLEVEL_ONLY_KEYS = {'background', 'config', 'autosize', 'padding', '$schema'}

class Parameter(_expr_core.OperatorMixin):
    """A Parameter object."""
    _schema: t.ClassVar[_TypeMap[Literal['object']]] = {'type': 'object'}

    def _compute_hash(self) -> str:
        """
        Compute a deterministic hash of the parameter specification.

        Includes parameter type, configuration, and context to ensure uniqueness.
        """
        pass

    def _get_param_hash_name(self) -> str:
        """Get a deterministic name based on the parameter specification hash."""
        pass

    def __init__(self, name: str | None=None, empty: Optional[bool]=Undefined, param: Optional[VariableParameter | TopLevelSelectionParameter | SelectionParameter]=Undefined, param_type: Optional[Literal['variable', 'selection']]=Undefined) -> None:
        self.empty = empty
        self.param = param
        self.param_type = param_type
        if name is None:
            name = self._get_param_hash_name()
            self._name_is_hashed = True
        else:
            self._name_is_hashed = False
        self.name = name
        if self.param is not None and (not utils.is_undefined(self.param)):
            self.param.name = self.name

    @utils.deprecated(version='5.0.0', alternative='to_dict', message="No need to call '.ref()' anymore.")
    def ref(self) -> dict[str, Any]:
        """'ref' is deprecated. No need to call '.ref()' anymore."""
        pass

    def to_dict(self) -> dict[str, str | dict[str, Any]]:
        pass

    def __invert__(self) -> PredicateComposition | Any:
        if self.param_type == 'selection':
            param_dict: dict[str, str | bool] = {'param': self.name}
            if isinstance(self.empty, bool):
                param_dict['empty'] = self.empty
            return core.PredicateComposition({'not': param_dict})
        else:
            return _expr_core.OperatorMixin.__invert__(self)

    def __and__(self, other: Any) -> PredicateComposition | Any:
        if self.param_type == 'selection':
            self_dict: dict[str, str | bool] = {'param': self.name}
            if isinstance(self.empty, bool):
                self_dict['empty'] = self.empty
            if isinstance(other, Parameter):
                other_dict: dict[str, str | bool] = {'param': other.name}
                if isinstance(other.empty, bool):
                    other_dict['empty'] = other.empty
                other = other_dict
            return core.PredicateComposition({'and': [self_dict, other]})
        else:
            return _expr_core.OperatorMixin.__and__(self, other)

    def __or__(self, other: Any) -> PredicateComposition | Any:
        if self.param_type == 'selection':
            self_dict: dict[str, str | bool] = {'param': self.name}
            if isinstance(self.empty, bool):
                self_dict['empty'] = self.empty
            if isinstance(other, Parameter):
                other_dict: dict[str, str | bool] = {'param': other.name}
                if isinstance(other.empty, bool):
                    other_dict['empty'] = other.empty
                other = other_dict
            return core.PredicateComposition({'or': [self_dict, other]})
        else:
            return _expr_core.OperatorMixin.__or__(self, other)

    def __repr__(self) -> str:
        return f'Parameter({self.name!r}, {self.param})'

    def _to_expr(self) -> str:
        pass

    def _from_expr(self, expr: IntoExpression) -> ParameterExpression:
        pass

    def __getattr__(self, field_name: str) -> GetAttrExpression | SelectionExpression:
        if field_name.startswith('__') and field_name.endswith('__'):
            raise AttributeError(field_name)
        _attrexpr = _expr_core.GetAttrExpression(self.name, field_name)
        if check_fields_and_encodings(self, field_name):
            return SelectionExpression(_attrexpr)
        return _expr_core.GetAttrExpression(self.name, field_name)

    def __getitem__(self, field_name: str) -> GetItemExpression:
        return _expr_core.GetItemExpression(self.name, field_name)
SelectionPredicateComposition = core.PredicateComposition

class ParameterExpression(_expr_core.OperatorMixin):
    _schema: t.ClassVar[_TypeMap[Literal['object']]] = {'type': 'object'}

    def __init__(self, expr: IntoExpression) -> None:
        self.expr = expr

    def to_dict(self) -> dict[str, str]:
        pass

    def _to_expr(self) -> str:
        pass

    def _from_expr(self, expr: IntoExpression) -> ParameterExpression:
        pass

class SelectionExpression(_expr_core.OperatorMixin):
    _schema: t.ClassVar[_TypeMap[Literal['object']]] = {'type': 'object'}

    def __init__(self, expr: IntoExpression) -> None:
        self.expr = expr

    def to_dict(self) -> dict[str, str]:
        pass

    def _to_expr(self) -> str:
        pass

    def _from_expr(self, expr: IntoExpression) -> SelectionExpression:
        pass

def check_fields_and_encodings(parameter: Parameter, field_name: str) -> bool:
    pass
_TestPredicateType: TypeAlias = str | _expr_core.Expression | core.PredicateComposition
'https://vega.github.io/vega-lite/docs/predicate.html'
_PredicateType: TypeAlias = Union[Parameter, core.Expr, '_ConditionExtra', _TestPredicateType, _expr_core.OperatorMixin]
'Permitted types for `predicate`.'
_ComposablePredicateType: TypeAlias = _expr_core.OperatorMixin | core.PredicateComposition
'Permitted types for `&` reduced predicates.'
_StatementType: TypeAlias = SchemaBase | Map | str
'Permitted types for `if_true`/`if_false`.\n\nIn python terms:\n```py\nif _PredicateType:\n    return _StatementType\nelif _PredicateType:\n    return _StatementType\nelse:\n    return _StatementType\n```\n'
_FieldEqualType: TypeAlias = Union['IntoExpression', Parameter, SchemaBase]
'\nPermitted types for equality checks on field values.\n\nApplies to the following context(s):\n\n    import altair as alt\n\n    alt.datum.field == ...\n    alt.FieldEqualPredicate(field="field", equal=...)\n    alt.when(field=...)\n    alt.when().then().when(field=...)\n    alt.Chart.transform_filter(field=...)\n'

def _is_test_predicate(obj: Any) -> TypeIs[_TestPredicateType]:
    pass

def _get_predicate_expr(p: Parameter) -> Optional[_TestPredicateType]:
    pass

def _predicate_to_condition(predicate: _PredicateType, *, empty: Optional[bool]=Undefined) -> _Condition:
    pass

def _condition_to_selection(condition: _Condition, if_true: _StatementType, if_false: _StatementType, **kwargs: Any) -> SchemaBase | _Conditional[_Condition]:
    pass

class _ConditionExtra(TypedDict, closed=True, total=False):
    empty: Optional[bool]
    param: Parameter | str
    test: _TestPredicateType
    value: Any
    __extra_items__: _StatementType | OneOrSeq[PrimitiveValue_T]
_Condition: TypeAlias = _ConditionExtra
'\nA singular, *possibly* non-chainable condition produced by ``.when()``.\n\nThe default **permissive** representation.\n\nAllows arbitrary additional keys that *may* be present in a `Conditional Field`_\nbut not a `Conditional Value`_.\n\n.. _Conditional Field:\n    https://vega.github.io/vega-lite/docs/condition.html#field\n.. _Conditional Value:\n    https://vega.github.io/vega-lite/docs/condition.html#value\n'

class _ConditionClosed(TypedDict, closed=True, total=False):
    empty: Optional[bool]
    param: Parameter | str
    test: _TestPredicateType
    value: Any
_Conditions: TypeAlias = list[_ConditionClosed]
'\nChainable conditions produced by ``.when()`` and ``Then.when()``.\n\nAll must be a `Conditional Value`_.\n\n.. _Conditional Value:\n    https://vega.github.io/vega-lite/docs/condition.html#value\n'
_C = TypeVar('_C', _Conditions, _Condition)

class _Conditional(TypedDict, t.Generic[_C], total=False):
    """
    A dictionary representation of a conditional encoding or property.

    Parameters
    ----------
    condition
        One or more (predicate, statement) pairs which each form a condition.
    value
        An optional default value, used when no predicates were met.
    """
    condition: Required[_C]
    value: Any
IntoCondition: TypeAlias = ConditionLike | _Conditional[Any]
'\nAnything that can be converted into a conditional encoding or property.\n\nNotes\n-----\nRepresents all outputs from `when-then-otherwise` conditions, which are not ``SchemaBase`` types.\n'

class _Value(TypedDict, closed=True, total=False):
    value: Required[Any]
    __extra_items__: Any

def _reveal_parsed_shorthand(obj: Map, /) -> dict[str, Any]:
    pass

def _is_extra(*objs: Any, kwds: Map) -> Iterator[bool]:
    pass

def _is_condition_extra(obj: Any, *objs: Any, kwds: Map) -> TypeIs[_Condition]:
    pass

def _is_condition_closed(obj: Map) -> TypeIs[_ConditionClosed]:
    """Return `True` if ``obj`` can be used in a chained condition."""
    pass

def _parse_when_constraints(constraints: dict[str, _FieldEqualType], /) -> Iterator[BinaryExpression]:
    """
    Wrap kwargs with `alt.datum`.

    ```py
    # before
    alt.when(alt.datum.Origin == "Europe")

    # after
    alt.when(Origin="Europe")
    ```
    """
    pass

def _validate_composables(predicates: Iterable[Any], /) -> Iterator[_ComposablePredicateType]:
    pass

def _parse_when_compose(predicates: tuple[Any, ...], constraints: dict[str, _FieldEqualType], /) -> BinaryExpression:
    """
    Compose an `&` reduction predicate.

    Parameters
    ----------
    predicates
        Collected positional arguments.
    constraints
        Collected keyword arguments.

    Raises
    ------
    TypeError
        On the first non ``_ComposablePredicateType`` of `predicates`
    """
    pass

def _parse_when(predicate: Optional[_PredicateType], *more_predicates: _ComposablePredicateType, empty: Optional[bool], **constraints: _FieldEqualType) -> _Condition:
    pass

def _parse_literal(val: Any, /) -> dict[str, Any]:
    pass

def _parse_then(statement: _StatementType, kwds: dict[str, Any], /) -> dict[str, Any]:
    pass

def _parse_otherwise(statement: _StatementType, conditions: _Conditional[Any], kwds: dict[str, Any], /) -> SchemaBase | _Conditional[Any]:
    pass

class _BaseWhen(Protocol):
    _condition: _Condition

    def _when_then(self, statement: _StatementType, kwds: dict[str, Any], /) -> _ConditionClosed | _Condition:
        pass

class When(_BaseWhen):
    """
    Utility class for ``when-then-otherwise`` conditions.

    Represents the state after calling :func:`.when()`.

    This partial state requires calling :meth:`When.then()` to finish the condition.

    References
    ----------
    `polars.when <https://docs.pola.rs/py-polars/html/reference/expressions/api/polars.when.html>`__
    """

    def __init__(self, condition: _Condition, /) -> None:
        self._condition = condition

    def __repr__(self) -> str:
        return f'{type(self).__name__}({self._condition!r})'

    @overload
    def then(self, statement: str, /, **kwds: Any) -> Then[_Condition]:
        pass

    @overload
    def then(self, statement: _Value, /, **kwds: Any) -> Then[_Conditions]:
        pass

    @overload
    def then(self, statement: dict[str, Any] | SchemaBase, /, **kwds: Any) -> Then[Any]:
        pass

    def then(self, statement: _StatementType, /, **kwds: Any) -> Then[Any]:
        """
        Attach a statement to this predicate.

        Parameters
        ----------
        statement
            A spec or value to use when the preceding :func:`.when()` clause is true.

            .. note::
                ``str`` will be encoded as `shorthand`_.
        **kwds
            Additional keyword args are added to the resulting ``dict``.

        Returns
        -------
        :class:`Then`

        .. _shorthand:
            https://altair-viz.github.io/user_guide/encodings/index.html#encoding-shorthands

        Examples
        --------
        Simple conditions may be expressed without defining a default::

            import altair as alt
            from altair.datasets import data

            source = data.movies()
            predicate = (alt.datum["IMDB Rating"] == None) | (
                alt.datum["Rotten Tomatoes Rating"] == None
            )

            alt.Chart(source).mark_point(invalid=None).encode(
                x="IMDB Rating:Q",
                y="Rotten Tomatoes Rating:Q",
                color=alt.when(predicate).then(alt.value("grey")),
            )
        """
        pass

class Then(ConditionLike, t.Generic[_C]):
    """
    Utility class for ``when-then-otherwise`` conditions.

    Represents the state after calling :func:`.when().then()`.

    This state is a valid condition on its own.

    It can be further specified, via multiple chained `when-then` calls,
    or finalized with :meth:`Then.otherwise()`.

    References
    ----------
    `polars.when <https://docs.pola.rs/py-polars/html/reference/expressions/api/polars.when.html>`__
    """

    def __init__(self, conditions: _Conditional[_C], /) -> None:
        self.condition: _C = conditions['condition']

    @overload
    def otherwise(self, statement: _TSchemaBase, /, **kwds: Any) -> _TSchemaBase:
        pass

    @overload
    def otherwise(self, statement: str, /, **kwds: Any) -> _Conditional[_Condition]:
        pass

    @overload
    def otherwise(self, statement: _Value, /, **kwds: Any) -> _Conditional[_Conditions]:
        pass

    @overload
    def otherwise(self, statement: dict[str, Any], /, **kwds: Any) -> _Conditional[Any]:
        pass

    def otherwise(self, statement: _StatementType, /, **kwds: Any) -> SchemaBase | _Conditional[Any]:
        """
        Finalize the condition with a default value.

        Parameters
        ----------
        statement
            A spec or value to use when no predicates were met.

            .. note::
                Roughly equivalent to an ``else`` clause.

            .. note::
                ``str`` will be encoded as `shorthand`_.
        **kwds
            Additional keyword args are added to the resulting ``dict``.

        .. _shorthand:
            https://altair-viz.github.io/user_guide/encodings/index.html#encoding-shorthands

        Examples
        --------
        Points outside of ``brush`` will not appear highlighted::

            import altair as alt
            from altair.datasets import data

            source = data.cars()
            brush = alt.selection_interval()
            color = alt.when(brush).then("Origin:N").otherwise(alt.value("grey"))

            alt.Chart(source).mark_point().encode(
                x="Horsepower:Q",
                y="Miles_per_Gallon:Q",
                color=color,
            ).add_params(brush)
        """
        pass

    def when(self, predicate: Optional[_PredicateType]=Undefined, *more_predicates: _ComposablePredicateType, empty: Optional[bool]=Undefined, **constraints: _FieldEqualType) -> ChainedWhen:
        """
        Attach another predicate to the condition.

        The resulting predicate is an ``&`` reduction over ``predicate`` and optional ``*``, ``**``, arguments.

        Parameters
        ----------
        predicate
            A selection or test predicate. ``str`` input will be treated as a test operand.

            .. note::
                Accepts the same range of inputs as in :func:`.condition()`.
        *more_predicates
            Additional predicates, restricted to types supporting ``&``.
        empty
            For selection parameters, the predicate of empty selections returns ``True`` by default.
            Override this behavior, with ``empty=False``.

            .. note::
                When ``predicate`` is a ``Parameter`` that is used more than once,
                ``alt.when().then().when(..., empty=...)`` provides granular control for each occurrence.
        **constraints
            Specify `Field Equal Predicate`_'s.
            Shortcut for ``alt.datum.field_name == value``, see examples for usage.

        Returns
        -------
        :class:`ChainedWhen`
            A partial state which requires calling :meth:`ChainedWhen.then()` to finish the condition.

        .. _Field Equal Predicate:
            https://vega.github.io/vega-lite/docs/predicate.html#equal-predicate

        Examples
        --------
        Chain calls to express precise queries::

            import altair as alt
            from altair.datasets import data

            source = data.cars()
            color = (
                alt.when(alt.datum.Miles_per_Gallon >= 30, Origin="Europe")
                .then(alt.value("crimson"))
                .when(alt.datum.Horsepower > 150)
                .then(alt.value("goldenrod"))
                .otherwise(alt.value("grey"))
            )

            alt.Chart(source).mark_point().encode(x="Horsepower", y="Miles_per_Gallon", color=color)
        """
        pass

    def to_dict(self, *args: Any, **kwds: Any) -> _Conditional[_C]:
        pass

    def __deepcopy__(self, memo: Any) -> Self:
        return type(self)(_Conditional(condition=_deepcopy(self.condition, memo)))

    def __repr__(self) -> str:
        name = type(self).__name__
        COND = 'condition: '
        LB, RB = ('{', '}')
        if len(self.condition) == 1:
            args = f'{COND}{self.condition!r}'.replace('\n', '\n  ')
        else:
            conds = '\n    '.join((f'{c!r}' for c in self.condition))
            args = f'{COND}[\n    {conds}\n  ]'
        return f'{name}({LB}\n  {args}\n{RB})'

class ChainedWhen(_BaseWhen):
    """
    Utility class for ``when-then-otherwise`` conditions.

    Represents the state after calling :func:`.when().then().when()`.

    This partial state requires calling :meth:`ChainedWhen.then()` to finish the condition.

    References
    ----------
    `polars.when <https://docs.pola.rs/py-polars/html/reference/expressions/api/polars.when.html>`__
    """

    def __init__(self, condition: _Condition, conditions: _Conditional[_Conditions], /) -> None:
        self._condition = condition
        self._conditions = conditions

    def __repr__(self) -> str:
        return f'{type(self).__name__}(\n  {self._conditions!r},\n  {self._condition!r}\n)'

    def then(self, statement: _StatementType, /, **kwds: Any) -> Then[_Conditions]:
        """
        Attach a statement to this predicate.

        Parameters
        ----------
        statement
            A spec or value to use when the preceding :meth:`Then.when()` clause is true.

            .. note::
                ``str`` will be encoded as `shorthand`_.
        **kwds
            Additional keyword args are added to the resulting ``dict``.

        Returns
        -------
        :class:`Then`

        .. _shorthand:
            https://altair-viz.github.io/user_guide/encodings/index.html#encoding-shorthands

        Examples
        --------
        Multiple conditions with an implicit default::

            import altair as alt
            from altair.datasets import data

            source = data.movies()
            predicate = (alt.datum["IMDB Rating"] == None) | (
                alt.datum["Rotten Tomatoes Rating"] == None
            )
            color = (
                alt.when(predicate)
                .then(alt.value("grey"))
                .when(alt.datum["IMDB Votes"] < 5000)
                .then(alt.value("lightblue"))
            )

            alt.Chart(source).mark_point(invalid=None).encode(
                x="IMDB Rating:Q", y="Rotten Tomatoes Rating:Q", color=color
            )
        """
        pass

def when(predicate: Optional[_PredicateType]=Undefined, *more_predicates: _ComposablePredicateType, empty: Optional[bool]=Undefined, **constraints: _FieldEqualType) -> When:
    """
    Start a ``when-then-otherwise`` condition.

    The resulting predicate is an ``&`` reduction over ``predicate`` and optional ``*``, ``**``, arguments.

    Parameters
    ----------
    predicate
        A selection or test predicate. ``str`` input will be treated as a test operand.

        .. note::
            Accepts the same range of inputs as in :func:`.condition()`.
    *more_predicates
        Additional predicates, restricted to types supporting ``&``.
    empty
        For selection parameters, the predicate of empty selections returns ``True`` by default.
        Override this behavior, with ``empty=False``.

        .. note::
            When ``predicate`` is a ``Parameter`` that is used more than once,
            ``alt.when(..., empty=...)`` provides granular control for each occurrence.
    **constraints
        Specify `Field Equal Predicate`_'s.
        Shortcut for ``alt.datum.field_name == value``, see examples for usage.

    Returns
    -------
    :class:`When`
        A partial state which requires calling :meth:`When.then()` to finish the condition.

    Notes
    -----
    - Directly inspired by the ``when-then-otherwise`` syntax used in `polars.when`_.

    .. _Field Equal Predicate:
        https://vega.github.io/vega-lite/docs/predicate.html#equal-predicate
    .. _polars.when:
        https://docs.pola.rs/py-polars/html/reference/expressions/api/polars.when.html

    Examples
    --------
    Setting up a common chart::

        import altair as alt
        from altair.datasets import data

        source = data.cars()
        brush = alt.selection_interval()
        points = (
            alt.Chart(source)
            .mark_point()
            .encode(x="Horsepower", y="Miles_per_Gallon")
            .add_params(brush)
        )
        points

    Basic ``if-then-else`` conditions translate directly to ``when-then-otherwise``::

        points.encode(color=alt.when(brush).then("Origin").otherwise(alt.value("lightgray")))

    Omitting the ``.otherwise()`` clause will use the channel default instead::

        points.encode(color=alt.when(brush).then("Origin"))

    Predicates passed as positional arguments will be reduced with ``&``::

        points.encode(
            color=alt.when(
                brush, (alt.datum.Miles_per_Gallon >= 30) | (alt.datum.Horsepower >= 130)
            )
            .then("Origin")
            .otherwise(alt.value("lightgray"))
        )

    Using keyword-argument ``constraints`` can simplify compositions like::

        verbose_composition = (
            (alt.datum.Name == "Name_1")
            & (alt.datum.Color == "Green")
            & (alt.datum.Age == 25)
            & (alt.datum.StartDate == "2000-10-01")
        )
        when_verbose = alt.when(verbose_composition)
        when_concise = alt.when(Name="Name_1", Color="Green", Age=25, StartDate="2000-10-01")
    """
    pass

def value(value: Any, **kwargs: Any) -> _Value:
    """Specify a value for use in an encoding."""
    pass

def _make_param_obj(temp_name: str, value: Optional[Any], bind: Optional[Binding], expr: Optional[str | Expr | Expression], kwds: dict[str, Any]) -> tuple[VariableParameter | TopLevelSelectionParameter | SelectionParameter, Literal['variable', 'selection']]:
    pass

def param(name: str | None=None, value: Optional[Any]=Undefined, bind: Optional[Binding]=Undefined, empty: Optional[bool]=Undefined, expr: Optional[str | Expr | Expression]=Undefined, **kwds: Any) -> Parameter:
    """
    Create a named parameter, see https://altair-viz.github.io/user_guide/interactions/parameters.html for examples.

    Although both variable parameters and selection parameters can be created using
    this 'param' function, to create a selection parameter, it is recommended to use
    either 'selection_point' or 'selection_interval' instead.

    Parameters
    ----------
    name : string (optional)
        The name of the parameter. If not specified, a unique name will be
        created.
    value : any (optional)
        The default value of the parameter. If not specified, the parameter
        will be created without a default value.
    bind : :class:`Binding` (optional)
        Binds the parameter to an external input element such as a slider,
        selection list or radio button group.
    empty : boolean (optional)
        For selection parameters, the predicate of empty selections returns
        True by default. Override this behavior, by setting this property
        'empty=False'.
    expr : str, Expression (optional)
        An expression for the value of the parameter. This expression may
        include other parameters, in which case the parameter will
        automatically update in response to upstream parameter changes.
    **kwds :
        additional keywords will be used to construct a parameter.  If 'select'
        is among the keywords, then a selection parameter will be created.
        Otherwise, a variable parameter will be created.

    Returns
    -------
    parameter: Parameter
        The parameter object that can be used in chart creation.
    """
    pass

def _selection(type: Optional[SelectionType_T]=Undefined, **kwds: Any) -> Parameter:
    pass

@utils.deprecated(version='5.0.0', alternative="'selection_point()' or 'selection_interval()'", message='These functions also include more helpful docstrings.')
def selection(type: Optional[SelectionType_T]=Undefined, **kwds: Any) -> Parameter:
    """'selection' is deprecated use 'selection_point' or 'selection_interval' instead, depending on the type of parameter you want to create."""
    pass
_SelectionPointValue: TypeAlias = 'PrimitiveValue_T | Temporal | DateTime | Sequence[Mapping[SingleDefUnitChannel_T | LiteralString, PrimitiveValue_T | Temporal | DateTime]]'
'\nPoint selections can be initialized with a single primitive value:\n\n    import altair as alt\n\n    alt.selection_point(fields=["year"], value=1980)\n\n\nYou can also provide a sequence of mappings between ``encodings`` or ``fields`` to **values**:\n\n    alt.selection_point(\n        fields=["cylinders", "year"],\n        value=[{"cylinders": 4, "year": 1981}, {"cylinders": 8, "year": 1972}],\n    )\n'
_SelectionIntervalValueMap: TypeAlias = Mapping[SingleDefUnitChannel_T, tuple[bool, bool] | tuple[float, float] | tuple[str, str] | tuple['Temporal | DateTime', 'Temporal | DateTime'] | Sequence[bool] | Sequence[float] | Sequence[str] | Sequence['Temporal | DateTime']]
'\nInterval selections are initialized with a mapping between ``encodings`` to **values**:\n\n    import altair as alt\n\n    alt.selection_interval(\n        encodings=["longitude"],\n        empty=False,\n        value={"longitude": [-50, -110]},\n    )\n\nThe values specify the **start** and **end** of the interval selection.\n\nYou can use a ``tuple`` for type-checking each sequence has **two** elements:\n\n    alt.selection_interval(value={"x": (55, 160), "y": (13, 37)})\n\n\n.. note::\n\n    Unlike :func:`.selection_point()`, the use of ``None`` is not permitted.\n'

def selection_interval(name: str | None=None, value: Optional[_SelectionIntervalValueMap]=Undefined, bind: Optional[Binding | str]=Undefined, empty: Optional[bool]=Undefined, expr: Optional[str | Expr | Expression]=Undefined, encodings: Optional[Sequence[SingleDefUnitChannel_T]]=Undefined, on: Optional[str | MergedStreamKwds | DerivedStreamKwds]=Undefined, clear: Optional[str | bool | MergedStreamKwds | DerivedStreamKwds]=Undefined, resolve: Optional[SelectionResolution_T]=Undefined, mark: Optional[BrushConfig | BrushConfigKwds]=Undefined, translate: Optional[str | bool]=Undefined, zoom: Optional[str | bool]=Undefined, **kwds: Any) -> Parameter:
    """
    Create an interval selection parameter. Selection parameters define data queries that are driven by direct manipulation from user input (e.g., mouse clicks or drags). Interval selection parameters are used to select a continuous range of data values on drag, whereas point selection parameters (`selection_point`) are used to select multiple discrete data values.).

    Parameters
    ----------
    name : str (optional)
        The name of the parameter. If not specified, a unique name will be
        created.
    value : Any (optional)
        The default value of the parameter. If not specified, the parameter
        will be created without a default value.
    bind : :class:`Binding`, str (optional)
        Binds the parameter to an external input element such as a slider,
        selection list or radio button group.
    empty : bool (optional)
        For selection parameters, the predicate of empty selections returns
        True by default. Override this behavior, by setting this property
        'empty=False'.
    expr : :class:`Expr` (optional)
        An expression for the value of the parameter. This expression may
        include other parameters, in which case the parameter will
        automatically update in response to upstream parameter changes.
    encodings : Sequence[str] (optional)
        A list of encoding channels. The corresponding data field values
        must match for a data tuple to fall within the selection.
    on : str (optional)
        A Vega event stream (object or selector) that triggers the selection.
        For interval selections, the event stream must specify a start and end.
    clear : str, bool (optional)
        Clears the selection, emptying it of all values. This property can
        be an Event Stream or False to disable clear.  Default is 'dblclick'.
    resolve : Literal['global', 'union', 'intersect'] (optional)
        With layered and multi-view displays, a strategy that determines
        how selections' data queries are resolved when applied in a filter
        transform, conditional encoding rule, or scale domain.
        One of:

        * 'global': only one brush exists for the entire SPLOM. When the
          user begins to drag, any previous brushes are cleared, and a
          new one is constructed.
        * 'union': each cell contains its own brush, and points are
          highlighted if they lie within any of these individual brushes.
        * 'intersect': each cell contains its own brush, and points are
          highlighted only if they fall within all of these individual
          brushes.

        The default is 'global'.
    mark : :class:`BrushConfig` (optional)
        An interval selection also adds a rectangle mark to depict the
        extents of the interval. The ``mark`` property can be used to
        customize the appearance of the mark.
    translate : str, bool (optional)
        When truthy, allows a user to interactively move an interval
        selection back-and-forth. Can be True, False (to disable panning),
        or a Vega event stream definition which must include a start and
        end event to trigger continuous panning. Discrete panning (e.g.,
        pressing the left/right arrow keys) will be supported in future
        versions.
        The default value is True, which corresponds to
        [pointerdown, window:pointerup] > window:pointermove!
        This default allows users to click and drag within an interval
        selection to reposition it.
    zoom : str, bool (optional)
        When truthy, allows a user to interactively resize an interval
        selection. Can be True, False (to disable zooming), or a Vega
        event stream definition. Currently, only wheel events are supported,
        but custom event streams can still be used to specify filters,
        debouncing, and throttling. Future versions will expand the set of
        events that can trigger this transformation.
        The default value is True, which corresponds to wheel!. This
        default allows users to use the mouse wheel to resize an interval
        selection.
    **kwds : Any
        Additional keywords to control the selection.

    Returns
    -------
    parameter: Parameter
        The parameter object that can be used in chart creation.
    """
    pass

def selection_point(name: str | None=None, value: Optional[_SelectionPointValue]=Undefined, bind: Optional[Binding | str]=Undefined, empty: Optional[bool]=Undefined, expr: Optional[str | Expr | Expression]=Undefined, encodings: Optional[Sequence[SingleDefUnitChannel_T]]=Undefined, fields: Optional[Sequence[str]]=Undefined, on: Optional[str | MergedStreamKwds | DerivedStreamKwds]=Undefined, clear: Optional[str | bool | MergedStreamKwds | DerivedStreamKwds]=Undefined, resolve: Optional[SelectionResolution_T]=Undefined, toggle: Optional[str | bool]=Undefined, nearest: Optional[bool]=Undefined, **kwds: Any) -> Parameter:
    """
    Create a point selection parameter. Selection parameters define data queries that are driven by direct manipulation from user input (e.g., mouse clicks or drags). Point selection parameters are used to select multiple discrete data values; the first value is selected on click and additional values toggled on shift-click. To select a continuous range of data values on drag interval selection parameters (`selection_interval`) can be used instead.

    Parameters
    ----------
    name : str (optional)
        The name of the parameter. If not specified, a unique name will be
        created.
    value : Any (optional)
        The default value of the parameter. If not specified, the parameter
        will be created without a default value.
    bind : :class:`Binding`, str (optional)
        Binds the parameter to an external input element such as a slider,
        selection list or radio button group.
    empty : bool (optional)
        For selection parameters, the predicate of empty selections returns
        True by default. Override this behavior, by setting this property
        'empty=False'.
    expr : :class:`Expr` (optional)
        An expression for the value of the parameter. This expression may
        include other parameters, in which case the parameter will
        automatically update in response to upstream parameter changes.
    encodings : Sequence[str] (optional)
        A list of encoding channels. The corresponding data field values
        must match for a data tuple to fall within the selection.
    fields : Sequence[str] (optional)
        A list of field names whose values must match for a data tuple to
        fall within the selection.
    on : str (optional)
        A Vega event stream (object or selector) that triggers the selection.
        For interval selections, the event stream must specify a start and end.
    clear : str, bool (optional)
        Clears the selection, emptying it of all values. This property can
        be an Event Stream or False to disable clear.  Default is 'dblclick'.
    resolve : Literal['global', 'union', 'intersect'] (optional)
        With layered and multi-view displays, a strategy that determines
        how selections' data queries are resolved when applied in a filter
        transform, conditional encoding rule, or scale domain.
        One of:

        * 'global': only one brush exists for the entire SPLOM. When the
          user begins to drag, any previous brushes are cleared, and a
          new one is constructed.
        * 'union': each cell contains its own brush, and points are
          highlighted if they lie within any of these individual brushes.
        * 'intersect': each cell contains its own brush, and points are
          highlighted only if they fall within all of these individual
          brushes.

        The default is 'global'.
    toggle : str, bool (optional)
        Controls whether data values should be toggled (inserted or
        removed from a point selection) or only ever inserted into
        point selections.
        One of:

        * True (default): the toggle behavior, which corresponds to
          "event.shiftKey". As a result, data values are toggled
          when the user interacts with the shift-key pressed.
        * False: disables toggling behaviour; the selection will
          only ever contain a single data value corresponding
          to the most recent interaction.
        * A Vega expression which is re-evaluated as the user interacts.
          If the expression evaluates to True, the data value is
          toggled into or out of the point selection. If the expression
          evaluates to False, the point selection is first cleared, and
          the data value is then inserted. For example, setting the
          value to the Vega expression True will toggle data values
          without the user pressing the shift-key.

    nearest : bool (optional)
        When true, an invisible voronoi diagram is computed to accelerate
        discrete selection. The data value nearest the mouse cursor is
        added to the selection.  The default is False, which means that
        data values must be interacted with directly (e.g., clicked on)
        to be added to the selection.
    **kwds : Any
        Additional keywords to control the selection.

    Returns
    -------
    parameter: Parameter
        The parameter object that can be used in chart creation.
    """
    pass

@utils.deprecated(version='5.0.0', alternative='selection_point')
def selection_multi(**kwargs: Any) -> Parameter:
    """'selection_multi' is deprecated.  Use 'selection_point'."""
    pass

@utils.deprecated(version='5.0.0', alternative='selection_point')
def selection_single(**kwargs: Any) -> Parameter:
    """'selection_single' is deprecated.  Use 'selection_point'."""
    pass

def binding(input: str, *, autocomplete: Optional[str]=Undefined, debounce: Optional[float]=Undefined, element: Optional[str]=Undefined, name: Optional[str]=Undefined, placeholder: Optional[str]=Undefined) -> BindInput:
    """
    A generic binding.

    Parameters
    ----------
    input : str
        The type of input element to use. The valid values are ``"checkbox"``, ``"radio"``,
        ``"range"``, ``"select"``, and any other legal `HTML form input type
        <https://developer.mozilla.org/en-US/docs/Web/HTML/Element/input>`__.
    autocomplete : str
        A hint for form autofill. See the `HTML autocomplete attribute
        <https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/autocomplete>`__ for
        additional information.
    debounce : float
        If defined, delays event handling until the specified milliseconds have elapsed
        since the last event was fired.
    element : str
        An optional CSS selector string indicating the parent element to which the input
        element should be added. By default, all input elements are added within the parent
        container of the Vega view.
    name : str
        By default, the signal name is used to label input elements. This ``name`` property
        can be used instead to specify a custom label for the bound signal.
    placeholder : str
        Text that appears in the form control when it has no value set.
    """
    pass

@utils.use_signature_func(core.BindCheckbox)
def binding_checkbox(**kwargs: Any) -> BindCheckbox:
    """A checkbox binding."""
    pass

@utils.use_signature_func(core.BindRadioSelect)
def binding_radio(**kwargs: Any) -> BindRadioSelect:
    """A radio button binding."""
    pass

@utils.use_signature_func(core.BindRadioSelect)
def binding_select(**kwargs: Any) -> BindRadioSelect:
    """A select binding."""
    pass

@utils.use_signature_func(core.BindRange)
def binding_range(**kwargs: Any) -> BindRange:
    """A range binding."""
    pass

@overload
def condition(predicate: _PredicateType, if_true: _StatementType, if_false: _TSchemaBase, *, empty: Optional[bool]=..., **kwargs: Any) -> _TSchemaBase:
    pass

@overload
def condition(predicate: _PredicateType, if_true: Map | SchemaBase, if_false: Map | str, *, empty: Optional[bool]=..., **kwargs: Any) -> _Conditional[_Condition]:
    pass

@overload
def condition(predicate: _PredicateType, if_true: Map | str, if_false: Map, *, empty: Optional[bool]=..., **kwargs: Any) -> _Conditional[_Condition]:
    pass

@overload
def condition(predicate: _PredicateType, if_true: str, if_false: str, **kwargs: Any) -> Never:
    pass

def condition(predicate: _PredicateType, if_true: _StatementType, if_false: _StatementType, *, empty: Optional[bool]=Undefined, **kwargs: Any) -> SchemaBase | _Conditional[_Condition]:
    """
    A conditional attribute or encoding.

    Parameters
    ----------
    predicate: Parameter, PredicateComposition, expr.Expression, dict, or string
        the selection predicate or test predicate for the condition.
        if a string is passed, it will be treated as a test operand.
    if_true:
        the spec or object to use if the selection predicate is true
    if_false:
        the spec or object to use if the selection predicate is false
    empty
        For selection parameters, the predicate of empty selections returns ``True`` by default.
        Override this behavior, with ``empty=False``.

        .. note::
            When ``predicate`` is a ``Parameter`` that is used more than once,
            ``alt.condition(..., empty=...)`` provides granular control for each :func:`.condition()`.
    **kwargs:
        additional keyword args are added to the resulting dict

    Returns
    -------
    spec: dict or VegaLiteSchema
        the spec that describes the condition
    """
    pass

def _top_schema_base(obj: Any, /):
    """
    Enforces an intersection type w/ `SchemaBase` & `TopLevelMixin` objects.

    Use for methods, called from `TopLevelMixin` that are defined in `SchemaBase`.

    Notes
    -----
    - The `super` sub-branch is not statically checked *here*.
        - It would widen the inferred intersection to:
            - `(<subclass of SchemaBase and TopLevelMixin> | super)`
        - Both dunder attributes are not in the `super` type stubs
            - Requiring 2x *# type: ignore[attr-defined]*
    - However it is required at runtime for any cases that use `super(..., copy)`.
    - The inferred type **is** used statically **outside** of this function.
    """
    pass

class TopLevelMixin(mixins.ConfigMethodMixin):
    """Mixin for top-level chart objects such as Chart, LayeredChart, etc."""
    _class_is_valid_at_instantiation: bool = False
    data: Any

    def to_dict(self, validate: bool=True, *, format: Literal['vega-lite', 'vega']='vega-lite', ignore: list[str] | None=None, context: dict[str, Any] | None=None) -> dict[str, Any]:
        """
        Convert the chart to a dictionary suitable for JSON export.

        Parameters
        ----------
        validate : bool, optional
            If True (default), then validate the result against the schema.
        format : {"vega-lite", "vega"}, optional
            The chart specification format.
            The `"vega"` format relies on the active Vega-Lite compiler plugin, which
            by default requires the vl-convert-python package.
        ignore : list[str], optional
            A list of keys to ignore.
        context : dict[str, Any], optional
            A context dictionary.

        Raises
        ------
        SchemaValidationError :
            If ``validate`` and the result does not conform to the schema.

        Notes
        -----
        - ``ignore``, ``context`` are usually not needed to be specified as a user.
        - *Technical*: ``ignore`` will **not** be passed to child :meth:`.to_dict()`.
        """
        pass

    def to_json(self, validate: bool=True, indent: int | str | None=2, sort_keys: bool=True, *, format: Literal['vega-lite', 'vega']='vega-lite', ignore: list[str] | None=None, context: dict[str, Any] | None=None, ensure_ascii: bool=False, **kwargs: Any) -> str:
        """
        Convert a chart to a JSON string.

        Parameters
        ----------
        validate : bool, optional
            If True (default), then validate the result against the schema.
        indent : int, optional
            The number of spaces of indentation to use. The default is 2.
        sort_keys : bool, optional
            If True (default), sort keys in the output.
        format : {"vega-lite", "vega"}, optional
            The chart specification format.
            The `"vega"` format relies on the active Vega-Lite compiler plugin, which
            by default requires the vl-convert-python package.
        ignore : list[str], optional
            A list of keys to ignore.
        context : dict[str, Any], optional
            A context dictionary.
        ensure_ascii : bool, optional
            If False (default), allow UTF-8 characters in the output.
            If True, escape non-ASCII characters.
        **kwargs
            Additional keyword arguments are passed to ``json.dumps()``

        Raises
        ------
        SchemaValidationError :
            If ``validate`` and the result does not conform to the schema.

        Notes
        -----
        - ``ignore``, ``context`` are usually not needed to be specified as a user.
        - *Technical*: ``ignore`` will **not** be passed to child :meth:`.to_dict()`.
        """
        pass

    def to_html(self, base_url: str='https://cdn.jsdelivr.net/npm', output_div: str='vis', embed_options: dict[str, Any] | None=None, json_kwds: dict[str, Any] | None=None, fullhtml: bool=True, requirejs: bool=False, inline: bool=False, **kwargs: Any) -> str:
        """
        Embed a Vega/Vega-Lite spec into an HTML page.

        Parameters
        ----------
        base_url : string (optional)
            The base url from which to load the javascript libraries.
        output_div : string (optional)
            The id of the div element where the plot will be shown.
        embed_options : dict (optional)
            Dictionary of options to pass to the vega-embed script. Default
            entry is {'mode': mode}.
        json_kwds : dict (optional)
            Dictionary of keywords to pass to json.dumps().
        fullhtml : boolean (optional)
            If True (default) then return a full html page. If False, then return
            an HTML snippet that can be embedded into an HTML page.
        requirejs : boolean (optional)
            If False (default) then load libraries from base_url using <script>
            tags. If True, then load libraries using requirejs
        inline: bool (optional)
            If False (default), the required JavaScript libraries are loaded
            from a CDN location in the resulting html file.
            If True, the required JavaScript libraries are inlined into the resulting
            html file so that it will work without an internet connection.
            The vl-convert-python package is required if True.
        **kwargs :
            additional kwargs passed to spec_to_html.

        Returns
        -------
        output : string
            an HTML string for rendering the chart.
        """
        pass

    def to_url(self, *, fullscreen: bool=False, validate: bool=True) -> str:
        """
        Convert a chart to a URL that opens the chart specification in the Vega chart editor.

        The chart specification (including any inline data) is encoded in the URL.

        This method requires that the vl-convert-python package is installed.

        Parameters
        ----------
        fullscreen : bool
            If True, editor will open chart in fullscreen mode. Default False
        validate : boolean
            If True, then validate the input against the schema.
        """
        pass

    def open_editor(self, *, fullscreen: bool=False, validate: bool=True) -> None:
        """
        Opens the chart specification in the Vega chart editor using the default browser.

        Parameters
        ----------
        fullscreen : bool
            If True, editor will open chart in fullscreen mode. Default False
        validate : boolean
            If True, then validate the input against the schema.
        """
        pass

    def save(self, fp: str | Path | IO[Any], format: Literal['json', 'html', 'png', 'svg', 'pdf'] | None=None, override_data_transformer: bool=True, scale_factor: float=1.0, mode: str | None=None, vegalite_version: str=VEGALITE_VERSION, vega_version: str=VEGA_VERSION, vegaembed_version: str=VEGAEMBED_VERSION, embed_options: dict[str, Any] | None=None, json_kwds: dict[str, Any] | None=None, engine: str | None=None, inline: bool=False, **kwargs: Any) -> None:
        """
        Save a chart to file in a variety of formats.

        Supported formats are json, html, png, svg, pdf; the last three require
        the vl-convert-python package to be installed.

        Parameters
        ----------
        fp : string filename or file-like object
            file in which to write the chart.
        format : string (optional)
            the format to write: one of ['json', 'html', 'png', 'svg', 'pdf'].
            If not specified, the format will be determined from the filename.
        override_data_transformer : `boolean` (optional)
            If True (default), then the save action will be done with
            the MaxRowsError disabled. If False, then do not change the data
            transformer.
        scale_factor : float (optional)
            scale_factor to use to change size/resolution of png or svg output
        mode : string (optional)
            Must be 'vega-lite'. If not specified, then infer the mode from
            the '$schema' property of the spec, or the ``opt`` dictionary.
            If it's not specified in either of those places, then use 'vega-lite'.
        vegalite_version : string (optional)
            For html output, the version of vegalite.js to use
        vega_version : string (optional)
            For html output, the version of vega.js to use
        vegaembed_version : string (optional)
            For html output, the version of vegaembed.js to use
        embed_options : dict (optional)
            The vegaEmbed options dictionary. Default is {}
            (See https://github.com/vega/vega-embed for details)
        json_kwds : dict (optional)
            Additional keyword arguments are passed to the output method
            associated with the specified format.
        engine: string {'vl-convert'}
            the conversion engine to use for 'png', 'svg', and 'pdf' formats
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

    def __repr__(self) -> str:
        return f'alt.{self.__class__.__name__}(...)'

    def __add__(self, other: ChartType) -> LayerChart | FacetChart:
        if not is_chart_type(other):
            msg = 'Only Chart objects can be layered.'
            raise ValueError(msg)
        return layer(t.cast('ChartType', self), other)

    def __and__(self, other: ChartType) -> VConcatChart:
        if not is_chart_type(other):
            msg = 'Only Chart objects can be concatenated.'
            raise ValueError(msg)
        return vconcat(t.cast('ChartType', self), other)

    def __or__(self, other: ChartType) -> HConcatChart | ConcatChart:
        if not is_chart_type(other):
            msg = 'Only Chart objects can be concatenated.'
            raise ValueError(msg)
        elif isinstance(self, ConcatChart):
            return concat(self, other)
        else:
            return hconcat(t.cast('ChartType', self), other)

    def repeat(self, repeat: Optional[list[str]]=Undefined, row: Optional[list[str]]=Undefined, column: Optional[list[str]]=Undefined, layer: Optional[list[str]]=Undefined, columns: Optional[int]=Undefined, **kwargs: Any) -> RepeatChart:
        """
        Return a RepeatChart built from the chart.

        Fields within the chart can be set to correspond to the row or
        column using `alt.repeat('row')` and `alt.repeat('column')`.

        Parameters
        ----------
        repeat : list
            a list of data column names to be repeated. This cannot be
            used along with the ``row``, ``column`` or ``layer`` argument.
        row : list
            a list of data column names to be mapped to the row facet
        column : list
            a list of data column names to be mapped to the column facet
        layer : list
            a list of data column names to be layered. This cannot be
            used along with the ``row``, ``column`` or ``repeat`` argument.
        columns : int
            the maximum number of columns before wrapping. Only referenced
            if ``repeat`` is specified.
        **kwargs :
            additional keywords passed to RepeatChart.

        Returns
        -------
        chart : RepeatChart
            a repeated chart.
        """
        pass

    def properties(self, **kwargs: Any) -> Self:
        """
        Set top-level properties of the Chart.

        Argument names and types are the same as class initialization.
        """
        pass

    def project(self, type: Optional[ProjectionType_T | ProjectionType | ExprRef | Parameter]=Undefined, center: Optional[list[float] | Vector2number | ExprRef | Parameter]=Undefined, clipAngle: Optional[float | ExprRef | Parameter]=Undefined, clipExtent: Optional[list[list[float]] | Vector2Vector2number | ExprRef | Parameter]=Undefined, coefficient: Optional[float | ExprRef | Parameter]=Undefined, distance: Optional[float | ExprRef | Parameter]=Undefined, fraction: Optional[float | ExprRef | Parameter]=Undefined, lobes: Optional[float | ExprRef | Parameter]=Undefined, parallel: Optional[float | ExprRef | Parameter]=Undefined, precision: Optional[float | ExprRef | Parameter]=Undefined, radius: Optional[float | ExprRef | Parameter]=Undefined, ratio: Optional[float | ExprRef | Parameter]=Undefined, reflectX: Optional[bool | ExprRef | Parameter]=Undefined, reflectY: Optional[bool | ExprRef | Parameter]=Undefined, rotate: Optional[list[float] | Vector2number | Vector3number | ExprRef | Parameter]=Undefined, scale: Optional[float | ExprRef | Parameter]=Undefined, spacing: Optional[float | Vector2number | ExprRef | Parameter]=Undefined, tilt: Optional[float | ExprRef | Parameter]=Undefined, translate: Optional[list[float] | Vector2number | ExprRef | Parameter]=Undefined, **kwds: Any) -> Self:
        """
        Add a geographic projection to the chart.

        This is generally used either with ``mark_geoshape`` or with the
        ``latitude``/``longitude`` encodings.

        Available projection types are
        ['albers', 'albersUsa', 'azimuthalEqualArea', 'azimuthalEquidistant',
        'conicConformal', 'conicEqualArea', 'conicEquidistant', 'equalEarth', 'equirectangular',
        'gnomonic', 'identity', 'mercator', 'orthographic', 'stereographic', 'transverseMercator']

        Parameters
        ----------
        type : str
            The cartographic projection to use. This value is case-insensitive, for example
            `"albers"` and `"Albers"` indicate the same projection type. You can find all valid
            projection types [in the
            documentation](https://vega.github.io/vega-lite/docs/projection.html#projection-types).

            **Default value:** `equalEarth`
        center : List(float)
            Sets the projection's center to the specified center, a two-element array of
            longitude and latitude in degrees.

            **Default value:** `[0, 0]`
        clipAngle : float
            Sets the projection's clipping circle radius to the specified angle in degrees. If
            `null`, switches to [antimeridian](http://bl.ocks.org/mbostock/3788999) cutting
            rather than small-circle clipping.
        clipExtent : List(List(float))
            Sets the projection's viewport clip extent to the specified bounds in pixels. The
            extent bounds are specified as an array `[[x0, y0], [x1, y1]]`, where `x0` is the
            left-side of the viewport, `y0` is the top, `x1` is the right and `y1` is the
            bottom. If `null`, no viewport clipping is performed.
        coefficient : float
            The coefficient parameter for the ``hammer`` projection.

            **Default value:** ``2``
        distance : float
            For the ``satellite`` projection, the distance from the center of the sphere to the
            point of view, as a proportion of the sphere's radius. The recommended maximum clip
            angle for a given ``distance`` is acos(1 / distance) converted to degrees. If tilt
            is also applied, then more conservative clipping may be necessary.

            **Default value:** ``2.0``
        fraction : float
            The fraction parameter for the ``bottomley`` projection.

            **Default value:** ``0.5``, corresponding to a sin(ψ) where ψ = π/6.
        lobes : float
            The number of lobes in projections that support multi-lobe views: ``berghaus``,
            ``gingery``, or ``healpix``. The default value varies based on the projection type.
        parallel : float
            For conic projections, the `two standard parallels
            <https://en.wikipedia.org/wiki/Map_projection#Conic>`__ that define the map layout.
            The default depends on the specific conic projection used.
        precision : float
            Sets the threshold for the projection's [adaptive
            resampling](http://bl.ocks.org/mbostock/3795544) to the specified value in pixels.
            This value corresponds to the [Douglas-Peucker
            distance](http://en.wikipedia.org/wiki/Ramer%E2%80%93Douglas%E2%80%93Peucker_algorithm).
             If precision is not specified, returns the projection's current resampling
            precision which defaults to `√0.5 ≅ 0.70710…`.
        radius : float
            The radius parameter for the ``airy`` or ``gingery`` projection. The default value
            varies based on the projection type.
        ratio : float
            The ratio parameter for the ``hill``, ``hufnagel``, or ``wagner`` projections. The
            default value varies based on the projection type.
        reflectX : boolean
            Sets whether or not the x-dimension is reflected (negated) in the output.
        reflectY : boolean
            Sets whether or not the y-dimension is reflected (negated) in the output.
        rotate : List(float)
            Sets the projection's three-axis rotation to the specified angles, which must be a
            two- or three-element array of numbers [`lambda`, `phi`, `gamma`] specifying the
            rotation angles in degrees about each spherical axis. (These correspond to yaw,
            pitch and roll.)

            **Default value:** `[0, 0, 0]`
        scale : float
            The projection's scale (zoom) factor, overriding automatic fitting. The default
            scale is projection-specific. The scale factor corresponds linearly to the distance
            between projected points; however, scale factor values are not equivalent across
            projections.
        spacing : float
            The spacing parameter for the ``lagrange`` projection.

            **Default value:** ``0.5``
        tilt : float
            The tilt angle (in degrees) for the ``satellite`` projection.

            **Default value:** ``0``.
        translate : List(float)
            The projection's translation offset as a two-element array ``[tx, ty]``,
            overriding automatic fitting.

        """
        pass

    def _add_transform(self, *transforms: Transform) -> Self:
        """Copy the chart and add specified transforms to chart.transform."""
        pass

    def transform_aggregate(self, aggregate: Optional[list[AggregatedFieldDef]]=Undefined, groupby: Optional[list[str | FieldName]]=Undefined, **kwds: dict[str, Any] | str) -> Self:
        """
        Add an :class:`AggregateTransform` to the schema.

        Parameters
        ----------
        aggregate : List(:class:`AggregatedFieldDef`)
            Array of objects that define fields to aggregate.
        groupby : List(string)
            The data fields to group by. If not specified, a single group containing all data
            objects will be used.
        **kwds : Union[TypingDict[str, Any], str]
            additional keywords are converted to aggregates using standard
            shorthand parsing.

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        Examples
        --------
        The aggregate transform allows you to specify transforms directly using
        the same shorthand syntax as used in encodings:

        >>> import altair as alt
        >>> chart1 = alt.Chart().transform_aggregate(
        ...     mean_acc="mean(Acceleration)", groupby=["Origin"]
        ... )
        >>> print(chart1.transform[0].to_json())  # doctest: +NORMALIZE_WHITESPACE
        {
          "aggregate": [
            {
              "as": "mean_acc",
              "field": "Acceleration",
              "op": "mean"
            }
          ],
          "groupby": [
            "Origin"
          ]
        }

        It also supports including AggregatedFieldDef instances or dicts directly,
        so you can create the above transform like this:

        >>> chart2 = alt.Chart().transform_aggregate(
        ...     [alt.AggregatedFieldDef(field="Acceleration", op="mean", **{"as": "mean_acc"})],
        ...     groupby=["Origin"],
        ... )
        >>> chart2.transform == chart1.transform
        True

        See Also
        --------
        alt.AggregateTransform : underlying transform object

        """
        pass

    def transform_bin(self, as_: Optional[str | FieldName | list[str | FieldName]]=Undefined, field: Optional[str | FieldName]=Undefined, bin: Literal[True] | BinParams=True, **kwargs: Any) -> Self:
        """
        Add a :class:`BinTransform` to the schema.

        Parameters
        ----------
        as_ : anyOf(string, List(string))
            The output fields at which to write the start and end bin values.
        bin : anyOf(boolean, :class:`BinParams`)
            An object indicating bin properties, or simply ``true`` for using default bin
            parameters.
        field : string
            The data field to bin.

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        Examples
        --------
        >>> import altair as alt
        >>> chart = alt.Chart().transform_bin("x_binned", "x")
        >>> chart.transform[0]
        BinTransform({
          as: 'x_binned',
          bin: True,
          field: 'x'
        })

        >>> chart = alt.Chart().transform_bin("x_binned", "x", bin=alt.Bin(maxbins=10))
        >>> chart.transform[0]
        BinTransform({
          as: 'x_binned',
          bin: BinParams({
            maxbins: 10
          }),
          field: 'x'
        })

        See Also
        --------
        alt.BinTransform : underlying transform object

        """
        pass

    def transform_calculate(self, as_: Optional[str | FieldName]=Undefined, calculate: Optional[str | Expr | Expression]=Undefined, **kwargs: str | Expr | Expression) -> Self:
        """
        Add a :class:`CalculateTransform` to the schema.

        Parameters
        ----------
        as_ : string
            The field for storing the computed formula value.
        calculate : string or alt.expr.Expression
            An `expression <https://vega.github.io/vega-lite/docs/types.html#expression>`__
            string. Use the variable ``datum`` to refer to the current data object.
        **kwargs
            transforms can also be passed by keyword argument; see Examples

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        Examples
        --------
        >>> import altair as alt
        >>> from altair import datum, expr

        >>> chart = alt.Chart().transform_calculate(y=2 * expr.sin(datum.x))
        >>> chart.transform[0]
        CalculateTransform({
          as: 'y',
          calculate: (2 * sin(datum.x))
        })

        It's also possible to pass the ``CalculateTransform`` arguments directly:

        >>> kwds = {"as_": "y", "calculate": "2 * sin(datum.x)"}
        >>> chart = alt.Chart().transform_calculate(**kwds)
        >>> chart.transform[0]
        CalculateTransform({
          as: 'y',
          calculate: '2 * sin(datum.x)'
        })

        As the first form is easier to write and understand, that is the
        recommended method.

        See Also
        --------
        alt.CalculateTransform : underlying transform object
        """
        pass

    def transform_density(self, density: str | FieldName, as_: Optional[list[str | FieldName]]=Undefined, bandwidth: Optional[float]=Undefined, counts: Optional[bool]=Undefined, cumulative: Optional[bool]=Undefined, extent: Optional[list[float]]=Undefined, groupby: Optional[list[str | FieldName]]=Undefined, maxsteps: Optional[int]=Undefined, minsteps: Optional[int]=Undefined, steps: Optional[int]=Undefined, resolve: Optional[ResolveMode_T]=Undefined) -> Self:
        """
        Add a :class:`DensityTransform` to the spec.

        Parameters
        ----------
        density : str
            The data field for which to perform density estimation.
        as_ : [str, str]
            The output fields for the sample value and corresponding density estimate.
            **Default value:** ``["value", "density"]``
        bandwidth : float
            The bandwidth (standard deviation) of the Gaussian kernel. If unspecified or set to
            zero, the bandwidth value is automatically estimated from the input data using
            Scott's rule.
        counts : boolean
            A boolean flag indicating if the output values should be probability estimates
            (false) or smoothed counts (true).
            **Default value:** ``false``
        cumulative : boolean
            A boolean flag indicating whether to produce density estimates (false) or cumulative
            density estimates (true).
            **Default value:** ``false``
        extent : List([float, float])
            A [min, max] domain from which to sample the distribution. If unspecified, the
            extent will be determined by the observed minimum and maximum values of the density
            value field.
        groupby : List(str)
            The data fields to group by. If not specified, a single group containing all data
            objects will be used.
        maxsteps : int
            The maximum number of samples to take along the extent domain for plotting the
            density. **Default value:** ``200``
        minsteps : int
            The minimum number of samples to take along the extent domain for plotting the
            density. **Default value:** ``25``
        steps : int
            The exact number of samples to take along the extent domain for plotting the
            density. If specified, overrides both minsteps and maxsteps to set an exact number
            of uniform samples. Potentially useful in conjunction with a fixed extent to ensure
            consistent sample points for stacked densities.
        resolve : Literal['independent', 'shared']
            Indicates how parameters for multiple densities should be resolved. If
            ``"independent"``, each density may have its own domain extent and dynamic number of
            curve sample steps. If ``"shared"``, the KDE transform will ensure that all
            densities are defined over a shared domain and curve steps, enabling stacking.

            **Default value:** ``"shared"``
        """
        pass

    def transform_impute(self, impute: str | FieldName, key: str | FieldName, frame: Optional[list[int | None]]=Undefined, groupby: Optional[list[str | FieldName]]=Undefined, keyvals: Optional[list[Any] | ImputeSequence]=Undefined, method: Optional[ImputeMethod_T | ImputeMethod]=Undefined, value: Optional[Any]=Undefined) -> Self:
        """
        Add an :class:`ImputeTransform` to the schema.

        Parameters
        ----------
        impute : string
            The data field for which the missing values should be imputed.
        key : string
            A key field that uniquely identifies data objects within a group.
            Missing key values (those occurring in the data but not in the current group) will
            be imputed.
        frame : List(anyOf(None, int))
            A frame specification as a two-element array used to control the window over which
            the specified method is applied. The array entries should either be a number
            indicating the offset from the current data object, or null to indicate unbounded
            rows preceding or following the current data object.  For example, the value ``[-5,
            5]`` indicates that the window should include five objects preceding and five
            objects following the current object.
            **Default value:** :  ``[null, null]`` indicating that the window includes all
            objects.
        groupby : List(string)
            An optional array of fields by which to group the values.
            Imputation will then be performed on a per-group basis.
        keyvals : anyOf(List(Mapping(required=[])), :class:`ImputeSequence`)
            Defines the key values that should be considered for imputation.
            An array of key values or an object defining a `number sequence
            <https://vega.github.io/vega-lite/docs/impute.html#sequence-def>`__.
            If provided, this will be used in addition to the key values observed within the
            input data.  If not provided, the values will be derived from all unique values of
            the ``key`` field. For ``impute`` in ``encoding``, the key field is the x-field if
            the y-field is imputed, or vice versa.
            If there is no impute grouping, this property *must* be specified.
        method : :class:`ImputeMethod`
            The imputation method to use for the field value of imputed data objects.
            One of ``value``, ``mean``, ``median``, ``max`` or ``min``.
            **Default value:**  ``"value"``
        value : Mapping(required=[])
            The field value to use when the imputation ``method`` is ``"value"``.

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        See Also
        --------
        alt.ImputeTransform : underlying transform object
        """
        pass

    def transform_joinaggregate(self, joinaggregate: Optional[list[JoinAggregateFieldDef]]=Undefined, groupby: Optional[list[str | FieldName]]=Undefined, **kwargs: str) -> Self:
        """
        Add a :class:`JoinAggregateTransform` to the schema.

        Parameters
        ----------
        joinaggregate : List(:class:`JoinAggregateFieldDef`)
            The definition of the fields in the join aggregate, and what calculations to use.
        groupby : List(string)
            The data fields for partitioning the data objects into separate groups. If
            unspecified, all data points will be in a single group.
        **kwargs
            joinaggregates can also be passed by keyword argument; see Examples.

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        Examples
        --------
        >>> import altair as alt
        >>> chart = alt.Chart().transform_joinaggregate(x="sum(y)")
        >>> chart.transform[0]
        JoinAggregateTransform({
          joinaggregate: [JoinAggregateFieldDef({
            as: 'x',
            field: 'y',
            op: 'sum'
          })]
        })

        See Also
        --------
        alt.JoinAggregateTransform : underlying transform object
        """
        pass

    def transform_extent(self, extent: str | FieldName, param: str | ParameterName) -> Self:
        """
        Add a :class:`ExtentTransform` to the spec.

        Parameters
        ----------
        extent : str
            The field of which to get the extent.
        param : str
            The name of the output parameter which will be created by
            the extent transform.

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining
        """
        pass

    def transform_filter(self, predicate: Optional[_PredicateType]=Undefined, *more_predicates: _ComposablePredicateType, empty: Optional[bool]=Undefined, **constraints: _FieldEqualType) -> Self:
        """
        Add a :class:`FilterTransform` to the spec.

        The resulting predicate is an ``&`` reduction over ``predicate`` and optional ``*``, ``**``, arguments.

        Parameters
        ----------
        predicate
            A selection or test predicate. ``str`` input will be treated as a test operand.
        *more_predicates
            Additional predicates, restricted to types supporting ``&``.
        empty
            For selection parameters, the predicate of empty selections returns ``True`` by default.
            Override this behavior, with ``empty=False``.

            .. note::
                When ``predicate`` is a ``Parameter`` that is used more than once,
                ``self.transform_filter(..., empty=...)`` provides granular control for each occurrence.
        **constraints
            Specify `Field Equal Predicate`_'s.
            Shortcut for ``alt.datum.field_name == value``, see examples for usage.

        Warns
        -----
        AltairDeprecationWarning
            If called using ``filter`` as a keyword argument.

        See Also
        --------
        alt.when : Uses a similar syntax for defining conditional values.

        Notes
        -----
        - Directly inspired by the syntax used in `polars.DataFrame.filter`_.

        .. _Field Equal Predicate:
            https://vega.github.io/vega-lite/docs/predicate.html#equal-predicate
        .. _polars.DataFrame.filter:
            https://docs.pola.rs/api/python/stable/reference/dataframe/api/polars.DataFrame.filter.html

        Examples
        --------
        Setting up a common chart::

            import altair as alt
            from altair import datum
            from altair.datasets import data

            source = data.population.url
            chart = (
                alt.Chart(source)
                .mark_line()
                .encode(
                    x="age:O",
                    y="sum(people):Q",
                    color=alt.Color("year:O").legend(symbolType="square"),
                )
            )
            chart

        Singular predicates can be expressed via ``datum``::

            chart.transform_filter(datum.year <= 1980)

        We can also use selection parameters directly::

            selection = alt.selection_point(encodings=["color"], bind="legend")
            chart.transform_filter(selection).add_params(selection)

        Or a field predicate::

            between_1950_60 = alt.FieldRangePredicate(field="year", range=[1950, 1960])
            chart.transform_filter(between_1950_60) | chart.transform_filter(~between_1950_60)

        Predicates can be composed together using logical operands::

            chart.transform_filter(between_1950_60 | (datum.year == 1850))

        Predicates passed as positional arguments will be reduced with ``&``::

            chart.transform_filter(datum.year > 1980, datum.age != 90)

        Using keyword-argument ``constraints`` can simplify compositions like::

            verbose_composition = chart.transform_filter((datum.year == 2000) & (datum.sex == 1))
            chart.transform_filter(year=2000, sex=1)
        """
        pass

    def transform_flatten(self, flatten: list[str | FieldName], as_: Optional[list[str | FieldName]]=Undefined) -> Self:
        """
        Add a :class:`FlattenTransform` to the schema.

        Parameters
        ----------
        flatten : List(string)
            An array of one or more data fields containing arrays to flatten.
            If multiple fields are specified, their array values should have a parallel
            structure, ideally with the same length.
            If the lengths of parallel arrays do not match,
            the longest array will be used with ``null`` values added for missing entries.
        as : List(string)
            The output field names for extracted array values.
            **Default value:** The field name of the corresponding array field

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        See Also
        --------
        alt.FlattenTransform : underlying transform object
        """
        pass

    def transform_fold(self, fold: list[str | FieldName], as_: Optional[list[str | FieldName]]=Undefined) -> Self:
        """
        Add a :class:`FoldTransform` to the spec.

        Parameters
        ----------
        fold : List(string)
            An array of data fields indicating the properties to fold.
        as : [string, string]
            The output field names for the key and value properties produced by the fold
            transform. Default: ``["key", "value"]``

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        See Also
        --------
        Chart.transform_pivot : pivot transform - opposite of fold.
        alt.FoldTransform : underlying transform object
        """
        pass

    def transform_loess(self, on: str | FieldName, loess: str | FieldName, as_: Optional[list[str | FieldName]]=Undefined, bandwidth: Optional[float]=Undefined, groupby: Optional[list[str | FieldName]]=Undefined) -> Self:
        """
        Add a :class:`LoessTransform` to the spec.

        Parameters
        ----------
        on : str
            The data field of the independent variable to use a predictor.
        loess : str
            The data field of the dependent variable to smooth.
        as_ : [str, str]
            The output field names for the smoothed points generated by the loess transform.
            **Default value:** The field names of the input x and y values.
        bandwidth : float
            A bandwidth parameter in the range ``[0, 1]`` that determines the amount of
            smoothing. **Default value:** ``0.3``
        groupby : List(str)
            The data fields to group by. If not specified, a single group containing all data
            objects will be used.

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        See Also
        --------
        Chart.transform_regression: regression transform
        alt.LoessTransform : underlying transform object
        """
        pass

    def transform_lookup(self, lookup: Optional[str]=Undefined, from_: Optional[LookupData | LookupSelection]=Undefined, as_: Optional[str | FieldName | list[str | FieldName]]=Undefined, default: Optional[str]=Undefined, **kwargs: Any) -> Self:
        """
        Add a :class:`DataLookupTransform` or :class:`SelectionLookupTransform` to the chart.

        Parameters
        ----------
        lookup : string
            Key in primary data source.
        from_ : anyOf(:class:`LookupData`, :class:`LookupSelection`)
            Secondary data reference.
        as_ : anyOf(string, List(string))
            The output fields on which to store the looked up data values.

            For data lookups, this property may be left blank if ``from_.fields``
            has been specified (those field names will be used); if ``from_.fields``
            has not been specified, ``as_`` must be a string.

            For selection lookups, this property is optional: if unspecified,
            looked up values will be stored under a property named for the selection;
            and if specified, it must correspond to ``from_.fields``.
        default : string
            The default value to use if lookup fails. **Default value:** ``null``

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        See Also
        --------
        alt.DataLookupTransform : underlying transform object
        alt.SelectionLookupTransform : underlying transform object
        """
        pass

    def transform_pivot(self, pivot: str | FieldName, value: str | FieldName, groupby: Optional[list[str | FieldName]]=Undefined, limit: Optional[int]=Undefined, op: Optional[AggregateOp_T | AggregateOp]=Undefined) -> Self:
        """
        Add a :class:`PivotTransform` to the chart.

        Parameters
        ----------
        pivot : str
            The data field to pivot on. The unique values of this field become new field names
            in the output stream.
        value : str
            The data field to populate pivoted fields. The aggregate values of this field become
            the values of the new pivoted fields.
        groupby : List(str)
            The optional data fields to group by. If not specified, a single group containing
            all data objects will be used.
        limit : int
            An optional parameter indicating the maximum number of pivoted fields to generate.
            The default ( ``0`` ) applies no limit. The pivoted ``pivot`` names are sorted in
            ascending order prior to enforcing the limit.
            **Default value:** ``0``
        op : Literal['argmax', 'argmin', 'average', 'count', 'distinct', 'max', 'mean', 'median', 'min', 'missing', 'product', 'q1', 'q3', 'ci0', 'ci1', 'stderr', 'stdev', 'stdevp', 'sum', 'valid', 'values', 'variance', 'variancep', 'exponential', 'exponentialb']
            The aggregation operation to apply to grouped ``value`` field values.
            **Default value:** ``sum``

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        See Also
        --------
        Chart.transform_fold : fold transform - opposite of pivot.
        alt.PivotTransform : underlying transform object
        """
        pass

    def transform_quantile(self, quantile: str | FieldName, as_: Optional[list[str | FieldName]]=Undefined, groupby: Optional[list[str | FieldName]]=Undefined, probs: Optional[list[float]]=Undefined, step: Optional[float]=Undefined) -> Self:
        """
        Add a :class:`QuantileTransform` to the chart.

        Parameters
        ----------
        quantile : str
            The data field for which to perform quantile estimation.
        as : [str, str]
            The output field names for the probability and quantile values.
        groupby : List(str)
            The data fields to group by. If not specified, a single group containing all data
            objects will be used.
        probs : List(float)
            An array of probabilities in the range (0, 1) for which to compute quantile values.
            If not specified, the *step* parameter will be used.
        step : float
            A probability step size (default 0.01) for sampling quantile values. All values from
            one-half the step size up to 1 (exclusive) will be sampled. This parameter is only
            used if the *probs* parameter is not provided. **Default value:** ``["prob", "value"]``

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        See Also
        --------
        alt.QuantileTransform : underlying transform object
        """
        pass

    def transform_regression(self, on: str | FieldName, regression: str | FieldName, as_: Optional[list[str | FieldName]]=Undefined, extent: Optional[list[float]]=Undefined, groupby: Optional[list[str | FieldName]]=Undefined, method: Optional[Literal['linear', 'log', 'exp', 'pow', 'quad', 'poly']]=Undefined, order: Optional[int]=Undefined, params: Optional[bool]=Undefined) -> Self:
        """
        Add a :class:`RegressionTransform` to the chart.

        Parameters
        ----------
        on : str
            The data field of the independent variable to use a predictor.
        regression : str
            The data field of the dependent variable to predict.
        as_ : [str, str]
            The output field names for the smoothed points generated by the regression
            transform. **Default value:** The field names of the input x and y values.
        extent : [float, float]
            A [min, max] domain over the independent (x) field for the starting and ending
            points of the generated trend line.
        groupby : List(str)
            The data fields to group by. If not specified, a single group containing all data
            objects will be used.
        method : enum('linear', 'log', 'exp', 'pow', 'quad', 'poly')
            The functional form of the regression model. One of ``"linear"``, ``"log"``,
            ``"exp"``, ``"pow"``, ``"quad"``, or ``"poly"``.  **Default value:** ``"linear"``
        order : int
            The polynomial order (number of coefficients) for the 'poly' method.
            **Default value:** ``3``
        params : boolean
            A boolean flag indicating if the transform should return the regression model
            parameters (one object per group), rather than trend line points.
            The resulting objects include a ``coef`` array of fitted coefficient values
            (starting with the intercept term and then including terms of increasing order)
            and an ``rSquared`` value (indicating the total variance explained by the model).
            **Default value:** ``false``

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        See Also
        --------
        Chart.transform_loess : LOESS transform
        alt.RegressionTransform : underlying transform object
        """
        pass

    def transform_sample(self, sample: int=1000) -> Self:
        """
        Add a :class:`SampleTransform` to the schema.

        Parameters
        ----------
        sample : int
            The maximum number of data objects to include in the sample. Default: 1000.

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        See Also
        --------
        alt.SampleTransform : underlying transform object
        """
        pass

    def transform_stack(self, as_: str | FieldName | list[str], stack: str | FieldName, groupby: list[str | FieldName], offset: Optional[StackOffset_T]=Undefined, sort: Optional[list[SortField]]=Undefined) -> Self:
        """
        Add a :class:`StackTransform` to the schema.

        Parameters
        ----------
        as_ : anyOf(string, List(string))
            Output field names. This can be either a string or an array of strings with
            two elements denoting the name for the fields for stack start and stack end
            respectively.
            If a single string(eg."val") is provided, the end field will be "val_end".
        stack : string
            The field which is stacked.
        groupby : List(string)
            The data fields to group by.
        offset : enum('zero', 'center', 'normalize')
            Mode for stacking marks. Default: 'zero'.
        sort : List(:class:`SortField`)
            Field that determines the order of leaves in the stacked charts.

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        See Also
        --------
        alt.StackTransform : underlying transform object
        """
        pass

    def transform_timeunit(self, as_: Optional[str | FieldName]=Undefined, field: Optional[str | FieldName]=Undefined, timeUnit: Optional[MultiTimeUnit_T | SingleTimeUnit_T | TimeUnit]=Undefined, **kwargs: str) -> Self:
        """
        Add a :class:`TimeUnitTransform` to the schema.

        Parameters
        ----------
        as_ : string
            The output field to write the timeUnit value.
        field : string
            The data field to apply time unit.
        timeUnit : str or :class:`TimeUnit`
            The timeUnit.
        **kwargs
            transforms can also be passed by keyword argument; see Examples

        Returns
        -------
        self : Chart object
            returns chart to allow for chaining

        Examples
        --------
        >>> import altair as alt
        >>> from altair import datum, expr

        >>> chart = alt.Chart().transform_timeunit(month="month(date)")
        >>> chart.transform[0]
        TimeUnitTransform({
          as: 'month',
          field: 'date',
          timeUnit: 'month'
        })

        It's also possible to pass the ``TimeUnitTransform`` arguments directly;
        this is most useful in cases where the desired field name is not a
        valid python identifier:

        >>> kwds = {"as": "month", "timeUnit": "month", "field": "The Month"}
        >>> chart = alt.Chart().transform_timeunit(**kwds)
        >>> chart.transform[0]
        TimeUnitTransform({
          as: 'month',
          field: 'The Month',
          timeUnit: 'month'
        })

        As the first form is easier to write and understand, that is the
        recommended method.

        See Also
        --------
        alt.TimeUnitTransform : underlying transform object

        """
        pass

    def transform_window(self, window: Optional[list[WindowFieldDef]]=Undefined, frame: Optional[list[int | None]]=Undefined, groupby: Optional[list[str]]=Undefined, ignorePeers: Optional[bool]=Undefined, sort: Optional[list[SortField | dict[str, str]]]=Undefined, **kwargs: str) -> Self:
        """
        Add a :class:`WindowTransform` to the schema.

        Parameters
        ----------
        window : List(:class:`WindowFieldDef`)
            The definition of the fields in the window, and what calculations to use.
        frame : List(anyOf(None, int))
            A frame specification as a two-element array indicating how the sliding window
            should proceed. The array entries should either be a number indicating the offset
            from the current data object, or null to indicate unbounded rows preceding or
            following the current data object. The default value is ``[null, 0]``, indicating
            that the sliding window includes the current object and all preceding objects. The
            value ``[-5, 5]`` indicates that the window should include five objects preceding
            and five objects following the current object. Finally, ``[null, null]`` indicates
            that the window frame should always include all data objects. The only operators
            affected are the aggregation operations and the ``first_value``, ``last_value``, and
            ``nth_value`` window operations. The other window operations are not affected by
            this.

            **Default value:** :  ``[null, 0]`` (includes the current object and all preceding
            objects)
        groupby : List(string)
            The data fields for partitioning the data objects into separate windows. If
            unspecified, all data points will be in a single group.
        ignorePeers : boolean
            Indicates if the sliding window frame should ignore peer values. (Peer values are
            those considered identical by the sort criteria). The default is false, causing the
            window frame to expand to include all peer values. If set to true, the window frame
            will be defined by offset values only. This setting only affects those operations
            that depend on the window frame, namely aggregation operations and the first_value,
            last_value, and nth_value window operations.

            **Default value:** ``false``
        sort : List(:class:`SortField`)
            A sort field definition for sorting data objects within a window. If two data
            objects are considered equal by the comparator, they are considered "peer" values of
            equal rank. If sort is not specified, the order is undefined: data objects are
            processed in the order they are observed and none are considered peers (the
            ignorePeers parameter is ignored and treated as if set to ``true`` ).
        **kwargs
            transforms can also be passed by keyword argument; see Examples

        Examples
        --------
        A cumulative line chart

        >>> import altair as alt
        >>> import numpy as np
        >>> import pandas as pd
        >>> data = pd.DataFrame({"x": np.arange(100), "y": np.random.randn(100)})
        >>> chart = (
        ...     alt.Chart(data)
        ...     .mark_line()
        ...     .encode(x="x:Q", y="ycuml:Q")
        ...     .transform_window(ycuml="sum(y)")
        ... )
        >>> chart.transform[0]
        WindowTransform({
          window: [WindowFieldDef({
            as: 'ycuml',
            field: 'y',
            op: 'sum'
          })]
        })

        """
        pass

    def _repr_mimebundle_(self, *args: Any, **kwds: Any) -> MimeBundleType | None:
        """Return a MIME bundle for display in Jupyter frontends."""
        pass

    def display(self, renderer: Optional[Literal['canvas', 'svg']]=Undefined, theme: Optional[str]=Undefined, actions: Optional[bool | dict[str, Any]]=Undefined, **kwargs: Any) -> None:
        """
        Display chart in Jupyter notebook or JupyterLab.

        Parameters are passed as options to vega-embed within supported frontends.
        See https://github.com/vega/vega-embed#options for details.

        Parameters
        ----------
        renderer : string ('canvas' or 'svg')
            The renderer to use
        theme : string
            The Vega theme name to use; see https://github.com/vega/vega-themes
        actions : bool or dict
            Specify whether action links ("Open In Vega Editor", etc.) are
            included in the view.
        **kwargs :
            Additional parameters are also passed to vega-embed as options.

        """
        pass

    @utils.deprecated(version='4.1.0', alternative='show')
    def serve(self, ip='127.0.0.1', port=8888, n_retries=50, files=None, jupyter_warning=True, open_browser=True, http_server=None, **kwargs) -> None:
        """'serve' is deprecated. Use 'show' instead."""
        pass

    def show(self) -> None:
        """Display the chart using the active renderer."""
        pass

    @utils.use_signature(core.Resolve)
    def _set_resolve(self, **kwargs: Any):
        """Copy the chart and update the resolve property with kwargs."""
        pass

    @utils.use_signature(core.AxisResolveMap)
    def resolve_axis(self, *args: Any, **kwargs: Any) -> Self:
        pass

    @utils.use_signature(core.LegendResolveMap)
    def resolve_legend(self, *args: Any, **kwargs: Any) -> Self:
        pass

    @utils.use_signature(core.ScaleResolveMap)
    def resolve_scale(self, *args: Any, **kwargs: Any) -> Self:
        pass

class _EncodingMixin(channels._EncodingMixin):
    data: Any

    def facet(self, facet: Optional[str | Facet]=Undefined, row: Optional[str | FacetFieldDef | Row]=Undefined, column: Optional[str | FacetFieldDef | Column]=Undefined, data: Optional[ChartDataType]=Undefined, columns: Optional[int]=Undefined, **kwargs: Any) -> FacetChart:
        """
        Create a facet chart from the current chart.

        Faceted charts require data to be specified at the top level; if data
        is not specified, the data from the current chart will be used at the
        top level.

        Parameters
        ----------
        facet : string, Facet (optional)
            The data column to use as an encoding for a wrapped facet.
            If specified, then neither row nor column may be specified.
        column : string, Column, FacetFieldDef (optional)
            The data column to use as an encoding for a column facet.
            May be combined with row argument, but not with facet argument.
        row : string or Row, FacetFieldDef (optional)
            The data column to use as an encoding for a row facet.
            May be combined with column argument, but not with facet argument.
        data : string or dataframe (optional)
            The dataset to use for faceting. If not supplied, then data must
            be specified in the top-level chart that calls this method.
        columns : integer
            the maximum number of columns for a wrapped facet.

        Returns
        -------
        self :
            for chaining
        """
        pass

class Chart(TopLevelMixin, _EncodingMixin, mixins.MarkMethodMixin, core.TopLevelUnitSpec):
    """
    Create a basic Altair/Vega-Lite chart.

    Although it is possible to set all Chart properties as constructor attributes,
    it is more idiomatic to use methods such as ``mark_point()``, ``encode()``,
    ``transform_filter()``, ``properties()``, etc. See Altair's documentation
    for details and examples: http://altair-viz.github.io/.

    Parameters
    ----------
    data : Data
        An object describing the data source
    mark : AnyMark
        A `MarkDef` or `CompositeMarkDef` object, or a string describing the mark type
        (one of `"arc"`, `"area"`, `"bar"`, `"circle"`, `"geoshape"`, `"image"`,
        `"line"`, `"point"`, `"rule"`, `"rect"`, `"square"`, `"text"`, `"tick"`,
        `"trail"`, `"boxplot"`, `"errorband"`, and `"errorbar"`).
    encoding : FacetedEncoding
        A key-value mapping between encoding channels and definition of fields.
    autosize : anyOf(AutosizeType, AutoSizeParams)
        Sets how the visualization size should be determined. If a string, should be one of
        `"pad"`, `"fit"` or `"none"`. Object values can additionally specify parameters for
        content sizing and automatic resizing. `"fit"` is only supported for single and
        layered views that don't use `rangeStep`.  Default value: `pad`
    background : string
        CSS color property to use as the background of visualization.

        **Default value:** none (transparent)
    config : Config
        Vega-Lite configuration object.  This property can only be defined at the top-level
        of a specification.
    description : string
        Description of this mark for commenting purpose.
    height : float
        The height of a visualization.
    name : string
        Name of the visualization for later reference.
    padding : Padding
        The default visualization padding, in pixels, from the edge of the visualization
        canvas to the data rectangle.  If a number, specifies padding for all sides. If an
        object, the value should have the format `{"left": 5, "top": 5, "right": 5,
        "bottom": 5}` to specify padding for each side of the visualization.  Default
        value: `5`
    projection : Projection
        An object defining properties of geographic projection.  Works with `"geoshape"`
        marks and `"point"` or `"line"` marks that have a channel (one or more of `"X"`,
        `"X2"`, `"Y"`, `"Y2"`) with type `"latitude"`, or `"longitude"`.
    selection : Mapping(required=[])
        A key-value mapping between selection names and definitions.
    title : anyOf(string, TitleParams)
        Title for the plot.
    transform : List(Transform)
        An array of data transformations such as filter and new field calculation.
    width : float
        The width of a visualization.
    """

    def __init__(self, data: Optional[ChartDataType]=Undefined, encoding: Optional[FacetedEncoding]=Undefined, mark: Optional[AnyMark | Mark_T | CompositeMark_T]=Undefined, width: Optional[float | dict[str, Any] | Step | Literal['container']]=Undefined, height: Optional[float | dict[str, Any] | Step | Literal['container']]=Undefined, **kwargs: Any) -> None:
        super().__init__(data=data, encoding=encoding, mark=mark, width=width, height=height, **kwargs)

    def _compute_hash(self) -> str:
        """Compute a deterministic hash of the chart specification."""
        pass

    def _get_view_hash_name(self) -> str:
        """Get a deterministic name based on the chart specification hash."""
        pass

    @classmethod
    def from_dict(cls: type[_TSchemaBase], dct: dict[str, Any], validate: bool=True) -> _TSchemaBase:
        """
        Construct a ``Chart`` from a dictionary representation.

        Parameters
        ----------
        dct : dictionary
            The dict from which to construct the ``Chart``.
        validate : boolean
            If True (default), then validate the input against the schema.

        Raises
        ------
        jsonschema.ValidationError :
            If ``validate`` and ``dct`` does not conform to the schema
        """
        pass

    def to_dict(self, validate: bool=True, *, format: Literal['vega-lite', 'vega']='vega-lite', ignore: list[str] | None=None, context: dict[str, Any] | None=None) -> dict[str, Any]:
        """
        Convert the ``Chart`` to a dictionary suitable for JSON export.

        Parameters
        ----------
        validate : bool, optional
            If True (default), then validate the result against the schema.
        format : {"vega-lite", "vega"}, optional
            The chart specification format.
            The `"vega"` format relies on the active Vega-Lite compiler plugin, which
            by default requires the vl-convert-python package.
        ignore : list[str], optional
            A list of keys to ignore.
        context : dict[str, Any], optional
            A context dictionary.

        Raises
        ------
        SchemaValidationError :
            If ``validate`` and the result does not conform to the schema.

        Notes
        -----
        - ``ignore``, ``context`` are usually not needed to be specified as a user.
        - *Technical*: ``ignore`` will **not** be passed to child :meth:`.to_dict()`.
        """
        pass

    def transformed_data(self, row_limit: int | None=None, exclude: Iterable[str] | None=None) -> DataFrameLike | None:
        """
        Evaluate a Chart's transforms.

        Evaluate the data transforms associated with a Chart and return the
        transformed data a DataFrame

        Parameters
        ----------
        row_limit : int (optional)
            Maximum number of rows to return for each DataFrame. None (default) for unlimited
        exclude : iterable of str
            Set of the names of charts to exclude

        Returns
        -------
        DataFrame
            Transformed data as a DataFrame
        """
        pass

    def add_params(self, *params: Parameter) -> Self:
        """Add one or more parameters to the chart."""
        pass

    @utils.deprecated(version='5.0.0', alternative='add_params')
    def add_selection(self, *params) -> Self:
        """'add_selection' is deprecated. Use 'add_params' instead."""
        pass

    def interactive(self, name: str | None=None, bind_x: bool=True, bind_y: bool=True) -> Self:
        """
        Make chart axes scales interactive.

        Parameters
        ----------
        name : string
            The parameter name to use for the axes scales. This name should be
            unique among all parameters within the chart.
        bind_x : boolean, default True
            If true, then bind the interactive scales to the x-axis
        bind_y : boolean, default True
            If true, then bind the interactive scales to the y-axis

        Returns
        -------
        chart :
            copy of self, with interactive axes added

        """
        pass

def _check_if_valid_subspec(spec: ConcatType | LayerType, classname: Literal['ConcatChart', 'FacetChart', 'HConcatChart', 'LayerChart', 'RepeatChart', 'VConcatChart']) -> None:
    """Raise a `TypeError` if `spec` is not a valid sub-spec."""
    pass

def _check_if_can_be_layered(spec: LayerType) -> None:
    """Raise a `TypeError` if `spec` cannot be layered."""
    pass

class RepeatChart(TopLevelMixin, core.TopLevelRepeatSpec):
    """A chart repeated across rows and columns with small changes."""

    def __init__(self, repeat: Optional[list[str] | LayerRepeatMapping | RepeatMapping]=Undefined, spec: Optional[ChartType]=Undefined, align: Optional[dict[str, Any] | SchemaBase | LayoutAlign_T]=Undefined, autosize: Optional[dict[str, Any] | SchemaBase | AutosizeType_T]=Undefined, background: Optional[str | dict[str, Any] | Parameter | SchemaBase | ColorName_T]=Undefined, bounds: Optional[Literal['full', 'flush']]=Undefined, center: Optional[bool | dict[str, Any] | SchemaBase]=Undefined, columns: Optional[int]=Undefined, config: Optional[dict[str, Any] | SchemaBase]=Undefined, data: Optional[ChartDataType]=Undefined, datasets: Optional[dict[str, Any] | SchemaBase]=Undefined, description: Optional[str]=Undefined, name: Optional[str]=Undefined, padding: Optional[dict[str, Any] | float | Parameter | SchemaBase]=Undefined, params: Optional[Sequence[_Parameter]]=Undefined, resolve: Optional[dict[str, Any] | SchemaBase]=Undefined, spacing: Optional[dict[str, Any] | float | SchemaBase]=Undefined, title: Optional[str | dict[str, Any] | SchemaBase | Sequence[str]]=Undefined, transform: Optional[Sequence[dict[str, Any] | SchemaBase]]=Undefined, usermeta: Optional[dict[str, Any] | SchemaBase]=Undefined, **kwds: Any) -> None:
        tp_name = type(self).__name__
        if utils.is_undefined(spec):
            msg = f'{tp_name!r} requires a `spec`, but got: {spec!r}'
            raise TypeError(msg)
        _check_if_valid_subspec(spec, 'RepeatChart')
        _spec_as_list = [spec]
        params, _spec_as_list = _combine_subchart_params(params, _spec_as_list)
        spec = _spec_as_list[0]
        if isinstance(spec, (Chart, LayerChart)):
            if utils.is_undefined(repeat):
                msg = f'{tp_name!r} requires a `repeat`, but got: {repeat!r}'
                raise TypeError(msg)
            params = _repeat_names(params, repeat, spec)
        super().__init__(repeat=repeat, spec=spec, align=align, autosize=autosize, background=background, bounds=bounds, center=center, columns=columns, config=config, data=data, datasets=datasets, description=description, name=name, padding=padding, params=params, resolve=resolve, spacing=spacing, title=title, transform=transform, usermeta=usermeta, **kwds)

    def transformed_data(self, row_limit: int | None=None, exclude: Iterable[str] | None=None) -> DataFrameLike | None:
        """
        Evaluate a RepeatChart's transforms.

        Evaluate the data transforms associated with a RepeatChart and return the
        transformed data a DataFrame

        Parameters
        ----------
        row_limit : int (optional)
            Maximum number of rows to return for each DataFrame. None (default) for unlimited
        exclude : iterable of str
            Set of the names of charts to exclude

        Raises
        ------
        NotImplementedError
            RepeatChart does not yet support transformed_data
        """
        pass

    def interactive(self, name: str | None=None, bind_x: bool=True, bind_y: bool=True) -> Self:
        """
        Make chart axes scales interactive.

        Parameters
        ----------
        name : string
            The parameter name to use for the axes scales. This name should be
            unique among all parameters within the chart.
        bind_x : boolean, default True
            If true, then bind the interactive scales to the x-axis
        bind_y : boolean, default True
            If true, then bind the interactive scales to the y-axis

        Returns
        -------
        chart :
            copy of self, with interactive axes added

        """
        pass

    def add_params(self, *params: Parameter) -> Self:
        """Add one or more parameters to the chart."""
        pass

    @utils.deprecated(version='5.0.0', alternative='add_params')
    def add_selection(self, *selections) -> Self:
        """'add_selection' is deprecated. Use 'add_params' instead."""
        pass

def repeat(repeater: Literal['row', 'column', 'repeat', 'layer']='repeat') -> RepeatRef:
    """
    Tie a channel to the row or column within a repeated chart.

    The output of this should be passed to the ``field`` attribute of
    a channel.

    Parameters
    ----------
    repeater : {'row'|'column'|'repeat'|'layer'}
        The repeater to tie the field to. Default is 'repeat'.

    Returns
    -------
    repeat : RepeatRef object
    """
    pass

class ConcatChart(TopLevelMixin, core.TopLevelConcatSpec):
    """A chart with horizontally-concatenated facets."""

    @utils.use_signature(core.TopLevelConcatSpec)
    def __init__(self, data: Optional[ChartDataType]=Undefined, concat: Sequence[ConcatType]=(), columns: Optional[float]=Undefined, **kwargs: Any) -> None:
        for spec in concat:
            _check_if_valid_subspec(spec, 'ConcatChart')
        super().__init__(data=data, concat=list(concat), columns=columns, **kwargs)
        self.concat: list[ChartType]
        self.params: Optional[Sequence[_Parameter]]
        self.data: Optional[ChartDataType]
        self.data, self.concat = _combine_subchart_data(self.data, self.concat)
        self.params, self.concat = _combine_subchart_params(self.params, self.concat)

    def __ior__(self, other: ChartType) -> Self:
        _check_if_valid_subspec(other, 'ConcatChart')
        self.concat.append(other)
        self.data, self.concat = _combine_subchart_data(self.data, self.concat)
        self.params, self.concat = _combine_subchart_params(self.params, self.concat)
        return self

    def __or__(self, other: ChartType) -> Self:
        copy = self.copy(deep=['concat'])
        copy |= other
        return copy

    def transformed_data(self, row_limit: int | None=None, exclude: Iterable[str] | None=None) -> list[DataFrameLike]:
        """
        Evaluate a ConcatChart's transforms.

        Evaluate the data transforms associated with a ConcatChart and return the
        transformed data for each subplot as a list of DataFrames.

        Parameters
        ----------
        row_limit : int (optional)
            Maximum number of rows to return for each DataFrame. None (default) for unlimited
        exclude : iterable of str
            Set of the names of charts to exclude

        Returns
        -------
        list of DataFrame
            Transformed data for each subplot as a list of DataFrames
        """
        pass

    def interactive(self, name: str | None=None, bind_x: bool=True, bind_y: bool=True) -> Self:
        """
        Make chart axes scales interactive.

        Parameters
        ----------
        name : string
            The parameter name to use for the axes scales. This name should be
            unique among all parameters within the chart.
        bind_x : boolean, default True
            If true, then bind the interactive scales to the x-axis
        bind_y : boolean, default True
            If true, then bind the interactive scales to the y-axis

        Returns
        -------
        chart :
            copy of self, with interactive axes added

        """
        pass

    def add_params(self, *params: Parameter) -> Self:
        """Add one or more parameters to the chart."""
        pass

    @utils.deprecated(version='5.0.0', alternative='add_params')
    def add_selection(self, *selections) -> Self:
        """'add_selection' is deprecated. Use 'add_params' instead."""
        pass

def concat(*charts: ConcatType, **kwargs: Any) -> ConcatChart:
    """Concatenate charts horizontally."""
    pass

class HConcatChart(TopLevelMixin, core.TopLevelHConcatSpec):
    """A chart with horizontally-concatenated facets."""

    @utils.use_signature(core.TopLevelHConcatSpec)
    def __init__(self, data: Optional[ChartDataType]=Undefined, hconcat: Sequence[ConcatType]=(), **kwargs: Any) -> None:
        for spec in hconcat:
            _check_if_valid_subspec(spec, 'HConcatChart')
        super().__init__(data=data, hconcat=list(hconcat), **kwargs)
        self.hconcat: list[ChartType]
        self.params: Optional[Sequence[_Parameter]]
        self.data: Optional[ChartDataType]
        self.data, self.hconcat = _combine_subchart_data(self.data, self.hconcat)
        self.params, self.hconcat = _combine_subchart_params(self.params, self.hconcat)

    def __ior__(self, other: ChartType) -> Self:
        _check_if_valid_subspec(other, 'HConcatChart')
        self.hconcat.append(other)
        self.data, self.hconcat = _combine_subchart_data(self.data, self.hconcat)
        self.params, self.hconcat = _combine_subchart_params(self.params, self.hconcat)
        return self

    def __or__(self, other: ChartType) -> Self:
        copy = self.copy(deep=['hconcat'])
        copy |= other
        return copy

    def transformed_data(self, row_limit: int | None=None, exclude: Iterable[str] | None=None) -> list[DataFrameLike]:
        """
        Evaluate an HConcatChart's transforms.

        Evaluate the data transforms associated with an HConcatChart and return the
        transformed data for each subplot as a list of DataFrames.

        Parameters
        ----------
        row_limit : int (optional)
            Maximum number of rows to return for each DataFrame. None (default) for unlimited
        exclude : iterable of str
            Set of the names of charts to exclude

        Returns
        -------
        list of DataFrame
            Transformed data for each subplot as a list of DataFrames
        """
        pass

    def interactive(self, name: str | None=None, bind_x: bool=True, bind_y: bool=True) -> Self:
        """
        Make chart axes scales interactive.

        Parameters
        ----------
        name : string
            The parameter name to use for the axes scales. This name should be
            unique among all parameters within the chart.
        bind_x : boolean, default True
            If true, then bind the interactive scales to the x-axis
        bind_y : boolean, default True
            If true, then bind the interactive scales to the y-axis

        Returns
        -------
        chart :
            copy of self, with interactive axes added

        """
        pass

    def add_params(self, *params: Parameter) -> Self:
        """Add one or more parameters to the chart."""
        pass

    @utils.deprecated(version='5.0.0', alternative='add_params')
    def add_selection(self, *selections) -> Self:
        """'add_selection' is deprecated. Use 'add_params' instead."""
        pass

def hconcat(*charts: ConcatType, **kwargs: Any) -> HConcatChart:
    """Concatenate charts horizontally."""
    pass

class VConcatChart(TopLevelMixin, core.TopLevelVConcatSpec):
    """A chart with vertically-concatenated facets."""

    @utils.use_signature(core.TopLevelVConcatSpec)
    def __init__(self, data: Optional[ChartDataType]=Undefined, vconcat: Sequence[ConcatType]=(), **kwargs: Any) -> None:
        for spec in vconcat:
            _check_if_valid_subspec(spec, 'VConcatChart')
        super().__init__(data=data, vconcat=list(vconcat), **kwargs)
        self.vconcat: list[ChartType]
        self.params: Optional[Sequence[_Parameter]]
        self.data: Optional[ChartDataType]
        self.data, self.vconcat = _combine_subchart_data(self.data, self.vconcat)
        self.params, self.vconcat = _combine_subchart_params(self.params, self.vconcat)

    def __iand__(self, other: ChartType) -> Self:
        _check_if_valid_subspec(other, 'VConcatChart')
        self.vconcat.append(other)
        self.data, self.vconcat = _combine_subchart_data(self.data, self.vconcat)
        self.params, self.vconcat = _combine_subchart_params(self.params, self.vconcat)
        return self

    def __and__(self, other: ChartType) -> Self:
        copy = self.copy(deep=['vconcat'])
        copy &= other
        return copy

    def transformed_data(self, row_limit: int | None=None, exclude: Iterable[str] | None=None) -> list[DataFrameLike]:
        """
        Evaluate a VConcatChart's transforms.

        Evaluate the data transforms associated with a VConcatChart and return the
        transformed data for each subplot as a list of DataFrames

        Parameters
        ----------
        row_limit : int (optional)
            Maximum number of rows to return for each DataFrame. None (default) for unlimited
        exclude : iterable of str
            Set of the names of charts to exclude

        Returns
        -------
        list of DataFrame
            Transformed data for each subplot as a list of DataFrames
        """
        pass

    def interactive(self, name: str | None=None, bind_x: bool=True, bind_y: bool=True) -> Self:
        """
        Make chart axes scales interactive.

        Parameters
        ----------
        name : string
            The parameter name to use for the axes scales. This name should be
            unique among all parameters within the chart.
        bind_x : boolean, default True
            If true, then bind the interactive scales to the x-axis
        bind_y : boolean, default True
            If true, then bind the interactive scales to the y-axis

        Returns
        -------
        chart :
            copy of self, with interactive axes added

        """
        pass

    def add_params(self, *params: Parameter) -> Self:
        """Add one or more parameters to the chart."""
        pass

    @utils.deprecated(version='5.0.0', alternative='add_params')
    def add_selection(self, *selections) -> Self:
        """'add_selection' is deprecated. Use 'add_params' instead."""
        pass

def vconcat(*charts: ConcatType, **kwargs: Any) -> VConcatChart:
    """Concatenate charts vertically."""
    pass

class LayerChart(TopLevelMixin, _EncodingMixin, core.TopLevelLayerSpec):
    """A Chart with layers within a single panel."""

    @utils.use_signature(core.TopLevelLayerSpec)
    def __init__(self, data: Optional[ChartDataType]=Undefined, layer: Sequence[LayerType]=(), **kwargs: Any) -> None:
        for spec in layer:
            _check_if_valid_subspec(spec, 'LayerChart')
            _check_if_can_be_layered(spec)
        super().__init__(data=data, layer=list(layer), **kwargs)
        self.layer: list[ChartType]
        self.params: Optional[Sequence[_Parameter]]
        self.data: Optional[ChartDataType]
        self.data, self.layer = _combine_subchart_data(self.data, self.layer)
        self.layer = _remove_duplicate_params(self.layer)
        self.params, self.layer = _combine_subchart_params(self.params, self.layer)
        layer_props = ('height', 'width', 'view')
        combined_dict, self.layer = _remove_layer_props(self, self.layer, layer_props)
        for prop in combined_dict:
            self[prop] = combined_dict[prop]

    def transformed_data(self, row_limit: int | None=None, exclude: Iterable[str] | None=None) -> list[DataFrameLike]:
        """
        Evaluate a LayerChart's transforms.

        Evaluate the data transforms associated with a LayerChart and return the
        transformed data for each layer as a list of DataFrames

        Parameters
        ----------
        row_limit : int (optional)
            Maximum number of rows to return for each DataFrame. None (default) for unlimited
        exclude : iterable of str
            Set of the names of charts to exclude

        Returns
        -------
        list of DataFrame
            Transformed data for each layer as a list of DataFrames
        """
        pass

    def __iadd__(self, other: ChartType) -> Self:
        _check_if_valid_subspec(other, 'LayerChart')
        _check_if_can_be_layered(other)
        self.layer.append(other)
        self.data, self.layer = _combine_subchart_data(self.data, self.layer)
        self.params, self.layer = _combine_subchart_params(self.params, self.layer)
        return self

    def __add__(self, other: ChartType) -> Self:
        copy = self.copy(deep=['layer'])
        copy += other
        return copy

    def add_layers(self, *layers: LayerChart | Chart) -> Self:
        pass

    def interactive(self, name: str | None=None, bind_x: bool=True, bind_y: bool=True) -> Self:
        """
        Make chart axes scales interactive.

        Parameters
        ----------
        name : string
            The parameter name to use for the axes scales. This name should be
            unique among all parameters within the chart.
        bind_x : boolean, default True
            If true, then bind the interactive scales to the x-axis
        bind_y : boolean, default True
            If true, then bind the interactive scales to the y-axis

        Returns
        -------
        chart :
            copy of self, with interactive axes added

        """
        pass

    def add_params(self, *params: Parameter) -> Self:
        """Add one or more parameters to the chart."""
        pass

    @utils.deprecated(version='5.0.0', alternative='add_params')
    def add_selection(self, *selections) -> Self:
        """'add_selection' is deprecated. Use 'add_params' instead."""
        pass
_FACET_CHANNELS = ('row', 'column', 'facet')

def _get_facet_spec(chart: LayerType) -> dict[str, Any]:
    """Return the facet-related encoding channels from a chart as a plain dict."""
    pass

def _hoist_facet_encodings(subcharts: Sequence[LayerType]) -> tuple[list[LayerType], dict[str, Any]]:
    """
    Extract common facet encodings from layers if all layers share them.

    If all subcharts have identical facet-related encodings (``row``, ``column``,
    ``facet``), strips those channels from each subchart's encoding and returns
    the cleaned subcharts together with the common facet encoding dict.  Returns
    ``(list(subcharts), {})`` when there is nothing to hoist (no facet encodings,
    or the specs differ across layers).
    """
    pass

def layer(*charts: LayerType, **kwargs: Any) -> LayerChart | FacetChart:
    """
    Layer multiple charts.

    When all charts share identical facet encodings (``row``, ``column``, or
    ``facet`` channels), those encodings are automatically hoisted and the
    result is a :class:`FacetChart` equivalent to calling
    ``.facet(row=..., column=...)`` after layering.
    """
    pass

class FacetChart(TopLevelMixin, core.TopLevelFacetSpec):
    """A Chart with layers within a single panel."""

    @utils.use_signature(core.TopLevelFacetSpec)
    def __init__(self, data: Optional[ChartDataType]=Undefined, spec: Optional[ChartType]=Undefined, facet: Optional[dict[str, Any] | SchemaBase]=Undefined, params: Optional[Sequence[_Parameter]]=Undefined, **kwargs: Any) -> None:
        if utils.is_undefined(spec):
            msg = f'{type(self).__name__!r} requires a `spec`, but got: {spec!r}'
            raise TypeError(msg)
        _check_if_valid_subspec(spec, 'FacetChart')
        _spec_as_list = [spec]
        params, _spec_as_list = _combine_subchart_params(params, _spec_as_list)
        spec = _spec_as_list[0]
        super().__init__(data=data, spec=spec, facet=facet, params=params, **kwargs)
        self.data: Optional[ChartDataType]
        self.spec: ChartType
        self.params: Optional[Sequence[_Parameter]]

    def transformed_data(self, row_limit: int | None=None, exclude: Iterable[str] | None=None) -> DataFrameLike | None:
        """
        Evaluate a FacetChart's transforms.

        Evaluate the data transforms associated with a FacetChart and return the
        transformed data a DataFrame

        Parameters
        ----------
        row_limit : int (optional)
            Maximum number of rows to return for each DataFrame. None (default) for unlimited
        exclude : iterable of str
            Set of the names of charts to exclude

        Returns
        -------
        DataFrame
            Transformed data as a DataFrame
        """
        pass

    def interactive(self, name: str | None=None, bind_x: bool=True, bind_y: bool=True) -> Self:
        """
        Make chart axes scales interactive.

        Parameters
        ----------
        name : string
            The parameter name to use for the axes scales. This name should be
            unique among all parameters within the chart.
        bind_x : boolean, default True
            If true, then bind the interactive scales to the x-axis
        bind_y : boolean, default True
            If true, then bind the interactive scales to the y-axis

        Returns
        -------
        chart :
            copy of self, with interactive axes added

        """
        pass

    def add_params(self, *params: Parameter) -> Self:
        """Add one or more parameters to the chart."""
        pass

    @utils.deprecated(version='5.0.0', alternative='add_params')
    def add_selection(self, *selections) -> Self:
        """'add_selection' is deprecated. Use 'add_params' instead."""
        pass

def topo_feature(url: str, feature: str, **kwargs: Any) -> UrlData:
    """
    A convenience function for extracting features from a topojson url.

    Parameters
    ----------
    url : string
        A URL from which to load the data set.

    feature : string
        The name of the TopoJSON object set to convert to a GeoJSON feature collection. For
        example, in a map of the world, there may be an object set named `"countries"`.
        Using the feature property, we can extract this set and generate a GeoJSON feature
        object for each country.

    **kwargs :
        additional keywords passed to TopoDataFormat
    """
    pass

def _combine_subchart_data(data: Optional[ChartDataType], subcharts: list[ChartType]) -> tuple[Optional[ChartDataType], list[ChartType]]:
    pass
_Parameter: TypeAlias = core.VariableParameter | core.TopLevelSelectionParameter | core.SelectionParameter

def _viewless_dict(param: _Parameter) -> dict[str, Any]:
    pass

def _needs_name(subchart: ChartType) -> bool:
    pass

def _prepare_to_lift(param: _Parameter) -> _Parameter:
    pass

def _remove_duplicate_params(layer: list[ChartType]) -> list[ChartType]:
    pass

def _view_base_for_chart(obj: Any) -> str:
    """Return a base view name for a chart/layer (for building position-based names)."""
    pass

def _view_name_for_param(subchart: ChartType, is_concat: bool) -> str:
    """View name for this subchart to add to a param's views."""
    pass

def _combine_subchart_params(params: Optional[Sequence[_Parameter]], subcharts: list[ChartType]) -> tuple[Optional[Sequence[_Parameter]], list[ChartType]]:
    pass

def _get_repeat_strings(repeat: list[str] | LayerRepeatMapping | RepeatMapping) -> list[str]:
    pass

def _extend_view_name(v: str, r: str, spec: Chart | LayerChart) -> str:
    pass

def _repeat_names(params: Optional[Sequence[_Parameter]], repeat: list[str] | LayerRepeatMapping | RepeatMapping, spec: Chart | LayerChart) -> Optional[Sequence[_Parameter]]:
    pass

def _remove_layer_props(chart: LayerChart, subcharts: list[ChartType], layer_props: Iterable[str]) -> tuple[dict[str, Any], list[ChartType]]:
    pass

@utils.use_signature_func(core.SequenceParams)
def sequence(start: Optional[float], stop: Optional[float | None]=None, step: Optional[float]=Undefined, as_: Optional[str]=Undefined, **kwds: Any) -> SequenceGenerator:
    """Sequence generator."""
    pass

@utils.use_signature_func(core.GraticuleParams)
def graticule(**kwds: Any) -> GraticuleGenerator:
    """Graticule generator."""
    pass

def sphere() -> SphereGenerator:
    """Sphere generator."""
    pass
ChartType: TypeAlias = Chart | RepeatChart | ConcatChart | HConcatChart | VConcatChart | FacetChart | LayerChart
ConcatType: TypeAlias = ChartType | core.FacetSpec | core.LayerSpec | core.RepeatSpec | core.FacetedUnitSpec | core.LayerRepeatSpec | core.NonNormalizedSpec | core.NonLayerRepeatSpec | core.ConcatSpecGenericSpec | core.ConcatSpecGenericSpec | core.HConcatSpecGenericSpec | core.VConcatSpecGenericSpec
LayerType: TypeAlias = ChartType | core.UnitSpec | core.LayerSpec

def is_chart_type(obj: Any) -> TypeIs[ChartType]:
    """
    Return `True` if the object is an Altair chart.

    This can be a basic chart but also a repeat, concat, or facet chart.
    """
    pass