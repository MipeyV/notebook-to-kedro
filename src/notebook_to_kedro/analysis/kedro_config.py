"""Read selected Kedro configuration names without constructing YAML values."""

from __future__ import annotations

import importlib
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

from notebook_to_kedro.exceptions import LocalOperationError

if TYPE_CHECKING:
    from types import ModuleType

_MAX_EVENTS = 8192
_MAX_DEPTH = 32
_MAX_KEY_CHARS = 256
_STRING_TAG = "tag:yaml.org,2002:str"


@dataclass(frozen=True, slots=True)
class ConfigNames:
    """Names and one-based lines, with a reason when lookup may be incomplete."""

    names: tuple[tuple[str, int], ...] = ()
    unresolved: tuple[tuple[int, str], ...] = ()


def _yaml_module() -> ModuleType:
    try:
        return importlib.import_module("yaml")
    except ModuleNotFoundError as error:
        if error.name != "yaml":
            raise
        raise LocalOperationError(
            "KA001", "Install notebook-to-kedro[kedro-audit] to audit Kedro configuration"
        ) from error


def _event_problem(yaml: ModuleType, source: str) -> tuple[int, str] | None:
    depth = 0
    for count, event in enumerate(yaml.parse(source, Loader=yaml.SafeLoader), 1):
        line = event.start_mark.line + 1
        if count > _MAX_EVENTS:
            return line, "YAML event limit exceeded"
        if (
            getattr(event, "anchor", None) is not None
            or getattr(event, "tag", None) is not None
            or (isinstance(event, yaml.DocumentStartEvent) and (event.version or event.tags))
        ):
            return line, "YAML tags, anchors and directives are unsupported"
        if isinstance(event, (yaml.MappingStartEvent, yaml.SequenceStartEvent)):
            depth += 1
            if depth > _MAX_DEPTH:
                return line, "YAML nesting limit exceeded"
        if isinstance(event, (yaml.MappingEndEvent, yaml.SequenceEndEvent)):
            depth -= 1
    return None


def inspect_kedro_config(source: str, *, parameters: bool) -> ConfigNames:
    """Extract literal mapping keys only, with bounded YAML event processing."""
    yaml = _yaml_module()
    try:
        problem = _event_problem(yaml, source)
        if problem is not None:
            return ConfigNames(unresolved=(problem,))
        document = yaml.compose(source, Loader=yaml.SafeLoader)
    except yaml.YAMLError as error:
        mark = getattr(error, "problem_mark", None)
        line = 1 if mark is None else mark.line + 1
        return ConfigNames(unresolved=((line, "Invalid or unsupported YAML document"),))

    if document is None:
        return ConfigNames()
    if not isinstance(document, yaml.MappingNode):
        return ConfigNames(unresolved=((document.start_mark.line + 1, "Expected a YAML mapping"),))
    return _mapping_names(yaml, document, parameters=parameters)


def _mapping_names(
    yaml: ModuleType,
    document: Any,  # noqa: ANN401 - runtime-checked PyYAML mapping, available with the extra
    *,
    parameters: bool,
) -> ConfigNames:
    names: dict[str, int] = {}
    unresolved: list[tuple[int, str]] = []
    ambiguous: set[str] = set()
    seen: set[str] = set()
    mappings = [(document, "")]
    while mappings:
        mapping, prefix = mappings.pop()
        for key, value in mapping.value:
            line = key.start_mark.line + 1
            if (
                not isinstance(key, yaml.ScalarNode)
                or key.tag != _STRING_TAG
                or not key.value
                or len(key.value) > _MAX_KEY_CHARS
                or not key.value.isprintable()
                or key.value.strip() != key.value
                or "{" in key.value
                or "}" in key.value
            ):
                unresolved.append((line, "Unsupported configuration key or dataset pattern"))
                continue
            if not prefix and key.value.startswith("_"):
                unresolved.append((line, "Private configuration key was not interpreted"))
                continue
            name = prefix + key.value
            if name in seen:
                ambiguous.add(name)
                unresolved.append((line, "Duplicate or ambiguous configuration key"))
            seen.add(name)
            if not parameters and not isinstance(value, yaml.MappingNode):
                unresolved.append((line, "Catalog declaration is not a literal mapping"))
                continue
            names[name] = line
            if parameters and isinstance(value, yaml.MappingNode):
                mappings.append((value, name + "."))

    # A duplicate parent makes all flattened descendants ambiguous.
    for duplicate in ambiguous:
        names = {
            name: line
            for name, line in names.items()
            if name != duplicate and not name.startswith(duplicate + ".")
        }
    return ConfigNames(tuple(sorted(names.items())), tuple(sorted(unresolved)))
