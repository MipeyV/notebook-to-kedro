"""Review one literal Kedro node-prefix correction without modifying the project."""

from __future__ import annotations

import codecs
import hashlib
import json
import keyword
import re
from dataclasses import asdict, dataclass, replace
from difflib import unified_diff
from itertools import accumulate
from pathlib import Path
from typing import TYPE_CHECKING

from notebook_to_kedro.analysis.kedro_pipeline import inspect_kedro_factory
from notebook_to_kedro.exceptions import LocalOperationError
from notebook_to_kedro.generation.writer import validate_project_files, write_project
from notebook_to_kedro.operations.kedro_audit import MAX_AUDIT_FILE_BYTES, read_audit_input

if TYPE_CHECKING:
    from notebook_to_kedro.analysis.kedro_pipeline import DeclaredNode, NodeNameLiteral
    from notebook_to_kedro.generation.kedro.profiles import KedroArchitectureProfile

_NAME = re.compile(r"[A-Za-z0-9_.-]{1,256}")


@dataclass(frozen=True, slots=True)
class KedroPrefixRequest:
    """Select the factory and explicit profile for a single-file review."""

    project_root: Path
    pipeline: Path
    profile: KedroArchitectureProfile
    factory: str = "create_pipeline"


@dataclass(frozen=True, slots=True)
class _NameChange:
    node_ordinal: int
    line: int
    before: str
    after: str


@dataclass(frozen=True, slots=True)
class KedroPrefixPlan:
    """Byte-bound preview of one candidate pipeline file."""

    request: KedroPrefixRequest
    source_sha256: str
    candidate_sha256: str
    changes: tuple[_NameChange, ...]
    diff: str
    candidate_source: str

    def _details(self) -> dict[str, object]:
        return {
            "schema_version": "1.0",
            "operation": "plan-kedro-prefix",
            "rule_id": "KP001",
            "rule_version": "1.0",
            "status": "changes_proposed" if self.changes else "no_changes",
            "scope": "selected_pipeline_node_name_literals",
            "execution_status": "not_run",
            "pipeline": self.request.pipeline.as_posix(),
            "factory": self.request.factory,
            "profile": self.request.profile.to_dict(),
            "profile_sha256": self.request.profile.sha256,
            "source_sha256": self.source_sha256,
            "candidate_sha256": self.candidate_sha256,
            "changes": tuple(asdict(change) for change in self.changes),
            "diff": self.diff,
        }

    @property
    def sha256(self) -> str:
        """Bind the normalized profile, original bytes and exact candidate evidence."""
        canonical = json.dumps(self._details(), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def to_dict(self) -> dict[str, object]:
        """Expose a detached review report without dumping the entire pipeline."""
        return {**self._details(), "plan_sha256": self.sha256}


def _names(nodes: tuple[DeclaredNode, ...], prefix: str) -> tuple[str, ...]:
    originals = []
    proposed = []
    for node in nodes:
        if node.name is None or _NAME.fullmatch(node.name) is None:
            raise LocalOperationError("KC001", "Every node needs a simple explicit name")
        name = node.name if node.name.startswith(prefix) else prefix + node.name
        if _NAME.fullmatch(name) is None:
            raise LocalOperationError("KC001", "Proposed name exceeds the supported name length")
        originals.append(node.name)
        proposed.append(name)
    if len(set(originals)) != len(originals) or len(set(proposed)) != len(proposed):
        raise LocalOperationError("KC001", "Existing or proposed node names collide")
    return tuple(proposed)


def _prefix_offset(raw: bytes, lines: list[int], span: NodeNameLiteral, name: str) -> int:
    if span.end_line != span.line or span.end_column is None:
        raise LocalOperationError("KC001", "A changed name must be one simple string literal")
    line_start = lines[span.line - 1]
    start = line_start + span.column
    token = raw[start : line_start + span.end_column]
    plain = name.encode("ascii")
    if token not in (b'"' + plain + b'"', b"'" + plain + b"'"):
        raise LocalOperationError("KC001", "A changed name must be one simple string literal")
    return start + 1


def _candidate(
    raw: bytes, changes: tuple[_NameChange, ...], literals: tuple[NodeNameLiteral, ...], prefix: str
) -> bytes:
    # AST offsets exclude a UTF-8 BOM and are byte offsets within physical source lines.
    bom = codecs.BOM_UTF8 if raw.startswith(codecs.BOM_UTF8) else b""
    lines = list(accumulate(map(len, raw[len(bom) :].splitlines(keepends=True)), initial=len(bom)))
    spans = {span.ordinal: span for span in literals}
    offsets = [
        _prefix_offset(raw, lines, spans[change.node_ordinal], change.before) for change in changes
    ]
    result = bytearray(raw)
    for offset in reversed(offsets):
        result[offset:offset] = prefix.encode("ascii")
    return bytes(result)


def _project_root(path: Path) -> Path:
    try:
        root = path.resolve(strict=True)
    except (OSError, RuntimeError) as error:
        raise LocalOperationError("KC001", "Choose an existing project directory") from error
    if not root.is_dir():
        raise LocalOperationError("KC001", "Choose an existing project directory")
    return root


def plan_kedro_node_prefix(request: KedroPrefixRequest) -> KedroPrefixPlan:
    """Propose only simple literal prefix insertions with all node names resolved."""
    prefix = request.profile.node_name_prefix
    if not prefix:
        raise LocalOperationError("KC001", "Select an architecture profile with a node prefix")
    if not request.factory.isidentifier() or keyword.iskeyword(request.factory):
        raise LocalOperationError("KC001", "Factory must be a Python identifier")
    root = _project_root(request.project_root)
    try:
        identity, raw = read_audit_input(root, request.pipeline, (".py",))
        source = raw.decode("utf-8-sig")
    except (OSError, UnicodeError) as error:
        raise LocalOperationError("KC001", "Cannot read the selected UTF-8 pipeline") from error
    validate_project_files({request.pipeline: ""})
    observed = inspect_kedro_factory(source, request.factory)
    if observed.unresolved:
        line, reason = observed.unresolved[0]
        raise LocalOperationError(
            "KC001", f"Unresolved pipeline declaration at line {line}: {reason}"
        )
    names = _names(observed.nodes, prefix)
    changes = tuple(
        _NameChange(node.ordinal, node.line, node.name, name)
        for node, name in zip(observed.nodes, names, strict=True)
        if node.name is not None and node.name != name
    )
    transformed = _candidate(raw, changes, observed.name_literals, prefix)
    if len(transformed) > MAX_AUDIT_FILE_BYTES:
        raise LocalOperationError("KC001", "Candidate exceeds the pipeline byte budget")
    candidate = inspect_kedro_factory(transformed.decode("utf-8-sig"), request.factory)
    expected = tuple(
        replace(node, name=name) for node, name in zip(observed.nodes, names, strict=True)
    )
    if candidate.unresolved or candidate.nodes != expected:
        raise LocalOperationError("KC001", "Candidate declarations differ beyond the name changes")
    diff = tuple(
        unified_diff(
            source.splitlines(),
            transformed.decode("utf-8-sig").splitlines(),
            fromfile=f"a/{identity.path}",
            tofile=f"b/{identity.path}",
            lineterm="",
        )
    )
    return KedroPrefixPlan(
        request,
        identity.sha256,
        hashlib.sha256(transformed).hexdigest(),
        changes,
        "\n".join((*diff, "")),
        transformed.decode("utf-8"),
    )


def export_kedro_node_prefix(
    request: KedroPrefixRequest, output: Path, *, approved_sha256: str
) -> tuple[Path, ...]:
    """Recompute an approved preview and publish only a disjoint review bundle."""
    plan = plan_kedro_node_prefix(request)
    if plan.sha256 != approved_sha256:
        raise LocalOperationError("KC002", "Review hash does not match the current plan")
    if not plan.changes:
        raise LocalOperationError("KC002", "There are no name changes to export")
    if output.is_symlink():
        raise LocalOperationError("KC002", "Review output cannot be a symbolic link")
    root = _project_root(request.project_root)
    try:
        destination = output.resolve()
    except (OSError, RuntimeError) as error:
        raise LocalOperationError("KC002", "Cannot resolve the review output directory") from error
    if destination.is_relative_to(root) or root.is_relative_to(destination):
        raise LocalOperationError(
            "KC002", "Choose a new review directory disjoint from the project"
        )
    return write_project(
        destination,
        {
            Path("plan.json"): json.dumps(plan.to_dict(), sort_keys=True, indent=2) + "\n",
            Path("changes.diff"): plan.diff,
            Path("candidate") / request.pipeline: plan.candidate_source,
        },
    )
