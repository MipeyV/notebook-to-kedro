"""Reconstruct literal node declarations in one Kedro factory without importing it."""

from __future__ import annotations

import ast
from dataclasses import dataclass

MAX_NODES = 256
_MAX_NAME_CHARS = 256
_CONSTRUCTORS = {"Pipeline", "pipeline", "Node", "node"}


@dataclass(frozen=True, slots=True)
class DeclaredNode:
    """One observed node call, with an ordinal independent of Kedro runtime naming."""

    ordinal: int
    line: int
    callable: str
    name: str | None
    inputs: tuple[str, ...]
    outputs: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class NodeNameLiteral:
    """Source location of an explicit node name, using AST UTF-8 byte columns."""

    ordinal: int
    line: int
    column: int
    end_line: int | None
    end_column: int | None


@dataclass(frozen=True, slots=True)
class PipelineDeclarations:
    """Observed declarations and source lines where reconstruction stopped."""

    nodes: tuple[DeclaredNode, ...]
    candidates: int | None
    unresolved: tuple[tuple[int, str], ...] = ()
    name_literals: tuple[NodeNameLiteral, ...] = ()


class _DynamicPipelineError(ValueError):
    def __init__(self, line: int, reason: str) -> None:
        super().__init__(reason)
        self.line = line


def _without_docstring(statements: list[ast.stmt]) -> list[ast.stmt]:
    if statements and isinstance(statements[0], ast.Expr):
        value = statements[0].value
        if isinstance(value, ast.Constant) and isinstance(value.value, str):
            return statements[1:]
    return statements


def _constructor_bindings(
    module: ast.Module, factory: str
) -> tuple[dict[str, str], ast.FunctionDef]:
    names: set[str] = set()
    constructors: dict[str, str] = {}
    found = None
    for statement in _without_docstring(module.body):
        if isinstance(statement, ast.FunctionDef) and statement.name == factory and found is None:
            found = statement
            continue
        if not isinstance(statement, (ast.Import, ast.ImportFrom)):
            raise _DynamicPipelineError(statement.lineno, "Unsupported module statement")
        for alias in statement.names:
            name = alias.asname or alias.name.split(".", 1)[0]
            if name in names or name in (factory, "*"):
                raise _DynamicPipelineError(statement.lineno, "Ambiguous import binding")
            names.add(name)
            if (
                isinstance(statement, ast.ImportFrom)
                and statement.level == 0
                and statement.module == "kedro.pipeline"
                and alias.name in _CONSTRUCTORS
            ):
                constructors[name] = alias.name
    if found is None:
        raise _DynamicPipelineError(1, "Selected factory is absent")
    return constructors, found


def _arguments(
    call: ast.Call, positional: tuple[str, ...], *, keyword_only: tuple[str, ...] = ()
) -> dict[str, ast.expr]:
    if len(call.args) > len(positional):
        raise ValueError("Unsupported positional arguments")
    result = dict(zip(positional, call.args, strict=False))
    for arg in call.keywords:
        if arg.arg not in (*positional, *keyword_only) or arg.arg in result:
            raise ValueError("Unsupported or duplicate keyword arguments")
        result[arg.arg] = arg.value
    return result


def _literal_name(value: ast.expr) -> str:
    if (
        isinstance(value, ast.Constant)
        and isinstance(value.value, str)
        and 0 < len(value.value) <= _MAX_NAME_CHARS
        and value.value.isprintable()
        and value.value.strip() == value.value
    ):
        return value.value
    raise ValueError("Expected a bounded literal name")


def _datasets(value: ast.expr) -> tuple[str, ...]:
    if isinstance(value, ast.Constant) and value.value is None:
        items: list[ast.expr] = []
    elif isinstance(value, ast.List):
        items = value.elts
    elif isinstance(value, ast.Dict):
        keys = [_literal_name(key) for key in value.keys if key is not None]
        if len(keys) != len(value.values) or len(set(keys)) != len(keys):
            raise ValueError("Unsupported dataset mapping keys")
        items = value.values
    else:
        items = [value]
    if len(items) > MAX_NODES:
        raise ValueError("Dataset binding limit exceeded")
    result = tuple(_literal_name(item) for item in items)
    if any("@" in name for name in result):
        raise ValueError("Transcoded datasets are outside this audit")
    return result


def _reference(expression: ast.expr) -> str:
    parts = []
    while isinstance(expression, ast.Attribute):
        parts.append(expression.attr)
        expression = expression.value
    if not isinstance(expression, ast.Name):
        raise ValueError("Callable must be a name or dotted reference")
    return ".".join([expression.id, *reversed(parts)])


def _node(
    expression: ast.expr, ordinal: int, constructors: dict[str, str]
) -> tuple[DeclaredNode, NodeNameLiteral | None]:
    if (
        not isinstance(expression, ast.Call)
        or not isinstance(expression.func, ast.Name)
        or constructors.get(expression.func.id) not in {"node", "Node"}
    ):
        raise ValueError("Expected a direct imported Kedro node call")
    args = _arguments(expression, ("func", "inputs", "outputs"), keyword_only=("name",))
    if not {"func", "inputs", "outputs"} <= args.keys():
        raise ValueError("A node must declare its callable, inputs and outputs")
    name = args.get("name")
    outputs = _datasets(args["outputs"])
    if any(value == "parameters" or value.startswith("params:") for value in outputs):
        raise ValueError("Parameter outputs are outside this audit")
    declared = DeclaredNode(
        ordinal,
        expression.lineno,
        _reference(args["func"]),
        None
        if name is None or (isinstance(name, ast.Constant) and name.value is None)
        else _literal_name(name),
        _datasets(args["inputs"]),
        outputs,
    )
    location = (
        None
        if not isinstance(name, ast.Constant) or name.value is None
        else NodeNameLiteral(
            ordinal, name.lineno, name.col_offset, name.end_lineno, name.end_col_offset
        )
    )
    return declared, location


def inspect_kedro_factory(source: str, factory: str) -> PipelineDeclarations:
    """Read a literal factory and retain unresolved candidates separately from observed nodes."""
    try:
        module = ast.parse(source)
        constructors, definition = _constructor_bindings(module, factory)
        body = _without_docstring(definition.body)
        args = definition.args
        if (
            definition.decorator_list
            or args.posonlyargs
            or args.args
            or args.vararg is not None
            or args.kwonlyargs
            or (args.kwarg is not None and args.kwarg.arg in constructors)
            or len(body) != 1
            or not isinstance(body[0], ast.Return)
        ):
            raise _DynamicPipelineError(definition.lineno, "Unsupported pipeline factory body")
        call = body[0].value
        if (
            not isinstance(call, ast.Call)
            or not isinstance(call.func, ast.Name)
            or constructors.get(call.func.id) not in {"Pipeline", "pipeline"}
        ):
            raise _DynamicPipelineError(
                body[0].lineno, "Expected a direct imported Kedro pipeline call"
            )
        try:
            items = _arguments(call, ("nodes",)).get("nodes")
        except ValueError as error:
            raise _DynamicPipelineError(call.lineno, str(error)) from error
        if not isinstance(items, (ast.List, ast.Tuple)) or len(items.elts) > MAX_NODES:
            raise _DynamicPipelineError(
                call.lineno, "Expected a bounded literal node list or tuple"
            )
    except SyntaxError as error:
        return PipelineDeclarations((), None, ((error.lineno or 1, "Invalid Python syntax"),))
    except RecursionError:
        return PipelineDeclarations((), None, ((1, "Python nesting limit exceeded"),))
    except _DynamicPipelineError as error:
        return PipelineDeclarations((), None, ((error.line, str(error)),))

    nodes = []
    unresolved = []
    literals = []
    for ordinal, expression in enumerate(items.elts, 1):
        try:
            node, literal = _node(expression, ordinal, constructors)
            nodes.append(node)
            if literal is not None:
                literals.append(literal)
        except ValueError as error:
            unresolved.append((expression.lineno, str(error)))
    return PipelineDeclarations(tuple(nodes), len(items.elts), tuple(unresolved), tuple(literals))
