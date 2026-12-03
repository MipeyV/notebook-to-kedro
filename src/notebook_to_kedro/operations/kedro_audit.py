"""Audit one explicitly selected Kedro pipeline and configuration snapshot."""

from __future__ import annotations

import hashlib
import keyword
import stat
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path, PureWindowsPath
from typing import TYPE_CHECKING, Literal

from notebook_to_kedro.analysis.kedro_config import ConfigNames, inspect_kedro_config
from notebook_to_kedro.analysis.kedro_pipeline import inspect_kedro_factory
from notebook_to_kedro.exceptions import LocalOperationError

if TYPE_CHECKING:
    from notebook_to_kedro.analysis.kedro_pipeline import DeclaredNode, PipelineDeclarations

MAX_AUDIT_FILE_BYTES = 128 * 1024
_ConfigState = Literal["inspected", "partial", "absent"]
_Lookup = Literal["declared", "not_found_in_selected_file", "unknown", "parameter_collection"]


@dataclass(frozen=True, slots=True)
class KedroAuditRequest:
    """Select one factory and two local configuration files relative to a project root."""

    project_root: Path
    pipeline: Path
    catalog: Path = Path("conf/base/catalog.yml")
    parameters: Path = Path("conf/base/parameters.yml")
    factory: str = "create_pipeline"


@dataclass(frozen=True, slots=True)
class _FileIdentity:
    path: str
    sha256: str
    size: int


@dataclass(frozen=True, slots=True)
class _Diagnostic:
    code: str
    severity: Literal["warning", "unresolved"]
    path: str
    line: int | None
    message: str


@dataclass(frozen=True, slots=True)
class _Config:
    path: str
    identity: _FileIdentity | None
    status: _ConfigState
    names: tuple[tuple[str, int], ...]


@dataclass(frozen=True, slots=True)
class _Edge:
    producer: int
    consumer: int
    dataset: str


@dataclass(frozen=True, slots=True)
class _Reference:
    node: int
    direction: Literal["input", "output"]
    kind: Literal["dataset", "parameter"]
    name: str
    selected_config: _Lookup
    declaration_line: int | None = None


@dataclass(frozen=True, slots=True)
class KedroAuditResult:
    """Immutable declarations, selected-file identities and limitations."""

    factory: str
    pipeline: _FileIdentity
    candidate_nodes: int | None
    nodes: tuple[DeclaredNode, ...]
    catalog: _Config
    parameters: _Config
    edges: tuple[_Edge, ...]
    references: tuple[_Reference, ...]
    diagnostics: tuple[_Diagnostic, ...]

    def to_dict(self) -> dict[str, object]:
        """Return detached JSON-compatible evidence for the selected scope."""
        partial = (
            self.candidate_nodes != len(self.nodes)
            or self.catalog.status != "inspected"
            or self.parameters.status != "inspected"
        )
        return {
            "schema_version": "1.0",
            "operation": "audit-kedro",
            "status": "partial" if partial else "inspected",
            "execution_status": "not_run",
            "scope": "selected_pipeline_and_literal_configuration_names",
            "uninspected": (
                "pipeline_registry_and_other_modules",
                "node_callable_bodies",
                "configuration_values_and_environment_overlays",
                "dataset_contents_and_runtime_behavior",
            ),
            **asdict(self),
        }


def read_audit_input(
    root: Path, relative: Path, suffixes: tuple[str, ...]
) -> tuple[_FileIdentity, bytes]:
    """Read bounded regular input bytes and bind their relative path and digest."""
    portable = PureWindowsPath(relative.as_posix())
    if (
        relative.is_absolute()
        or portable.drive
        or portable.root
        or ".." in relative.parts
        or "\\" in relative.as_posix()
        or any(":" in part or part.endswith((".", " ")) for part in relative.parts)
        or relative.suffix not in suffixes
    ):
        raise LocalOperationError("KA001", "Select a supported relative file inside project_root")
    current = root
    for part in relative.parts:
        current /= part
        info = current.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise LocalOperationError("KA001", "Audit paths cannot contain links or reparse points")
    if not stat.S_ISREG(info.st_mode) or info.st_size > MAX_AUDIT_FILE_BYTES:
        raise LocalOperationError("KA001", "Audit inputs must be bounded regular files")
    with current.open("rb") as stream:
        raw = stream.read(MAX_AUDIT_FILE_BYTES + 1)
    if len(raw) > MAX_AUDIT_FILE_BYTES:
        raise LocalOperationError("KA001", "Audit input exceeds the byte limit")
    return _FileIdentity(relative.as_posix(), hashlib.sha256(raw).hexdigest(), len(raw)), raw


def _read_config(
    root: Path, path: Path, diagnostics: list[_Diagnostic], *, parameters: bool
) -> _Config:
    try:
        identity, raw = read_audit_input(root, path, (".yml", ".yaml"))
    except FileNotFoundError:
        diagnostics.append(
            _Diagnostic("KA004", "unresolved", path.as_posix(), None, "Selected file is absent")
        )
        return _Config(path.as_posix(), None, "absent", ())
    names: ConfigNames = inspect_kedro_config(raw.decode("utf-8-sig"), parameters=parameters)
    diagnostics.extend(
        _Diagnostic("KA004", "unresolved", identity.path, line, message)
        for line, message in names.unresolved
    )
    return _Config(
        identity.path, identity, "partial" if names.unresolved else "inspected", names.names
    )


def _lookup(config: _Config, names: dict[str, int], name: str) -> tuple[_Lookup, int | None]:
    if name in names:
        return "declared", names[name]
    if config.status == "inspected":
        return "not_found_in_selected_file", None
    return "unknown", None


def _producers(
    pipeline: PipelineDeclarations, path: str, diagnostics: list[_Diagnostic]
) -> dict[str, list[int]]:
    producers: dict[str, list[int]] = defaultdict(list)
    explicit_names = Counter(node.name for node in pipeline.nodes if node.name is not None)
    for node in pipeline.nodes:
        if node.name is not None and explicit_names[node.name] > 1:
            diagnostics.append(
                _Diagnostic("KA007", "warning", path, node.line, "Repeated explicit node name")
            )
        for name in node.outputs:
            producers[name].append(node.ordinal)

    for name, nodes in sorted(producers.items()):
        if len(nodes) > 1:
            diagnostics.append(
                _Diagnostic("KA007", "warning", path, None, f"Repeated output declaration: {name}")
            )
    return producers


def _graph(
    pipeline: PipelineDeclarations,
    path: str,
    catalog: _Config,
    parameters: _Config,
    diagnostics: list[_Diagnostic],
) -> tuple[tuple[_Edge, ...], tuple[_Reference, ...]]:
    producers = _producers(pipeline, path, diagnostics)
    edges = []
    references = []
    catalog_names, parameter_names = dict(catalog.names), dict(parameters.names)
    for node in pipeline.nodes:
        for raw in dict.fromkeys(node.inputs):
            if raw == "parameters":
                references.append(
                    _Reference(node.ordinal, "input", "parameter", raw, "parameter_collection")
                )
            elif raw.startswith("params:"):
                name = raw.removeprefix("params:")
                state, line = _lookup(parameters, parameter_names, name)
                references.append(_Reference(node.ordinal, "input", "parameter", name, state, line))
                if state == "not_found_in_selected_file":
                    diagnostics.append(
                        _Diagnostic(
                            "KA006",
                            "warning",
                            path,
                            node.line,
                            f"Parameter absent from selected file: {name}",
                        )
                    )
            else:
                state, line = _lookup(catalog, catalog_names, raw)
                references.append(_Reference(node.ordinal, "input", "dataset", raw, state, line))
                if len(producers[raw]) == 1:
                    edges.append(_Edge(producers[raw][0], node.ordinal, raw))
                elif (
                    not producers[raw]
                    and not pipeline.unresolved
                    and state == "not_found_in_selected_file"
                ):
                    diagnostics.append(
                        _Diagnostic(
                            "KA005",
                            "warning",
                            path,
                            node.line,
                            f"No observed producer or selected catalog entry: {raw}",
                        )
                    )
        for name in dict.fromkeys(node.outputs):
            state, line = _lookup(catalog, catalog_names, name)
            references.append(_Reference(node.ordinal, "output", "dataset", name, state, line))
    return tuple(edges), tuple(references)


def audit_kedro_project(request: KedroAuditRequest) -> KedroAuditResult:
    """Observe declarations without importing application code or resolving configuration."""
    if not request.factory.isidentifier() or keyword.iskeyword(request.factory):
        raise LocalOperationError("KA001", "Factory must be a Python identifier")
    if request.catalog.as_posix().casefold() == request.parameters.as_posix().casefold():
        raise LocalOperationError("KA001", "Select distinct catalog and parameter files")
    try:
        root = request.project_root.resolve(strict=True)
        if not root.is_dir():
            raise LocalOperationError("KA001", "Choose an existing project directory")
        identity, raw = read_audit_input(root, request.pipeline, (".py",))
        pipeline = inspect_kedro_factory(raw.decode("utf-8-sig"), request.factory)
        diagnostics = [
            _Diagnostic("KA002", "unresolved", identity.path, line, reason)
            for line, reason in pipeline.unresolved
        ]
        catalog = _read_config(root, request.catalog, diagnostics, parameters=False)
        parameters = _read_config(root, request.parameters, diagnostics, parameters=True)
    except (OSError, UnicodeError, RuntimeError) as error:
        raise LocalOperationError(
            "KA001", "Cannot read the selected audit inputs as UTF-8 files"
        ) from error
    edges, references = _graph(pipeline, identity.path, catalog, parameters, diagnostics)
    return KedroAuditResult(
        request.factory,
        identity,
        pipeline.candidates,
        pipeline.nodes,
        catalog,
        parameters,
        edges,
        references,
        tuple(diagnostics),
    )
