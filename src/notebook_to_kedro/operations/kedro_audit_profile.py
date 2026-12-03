"""Check two existing profile conventions against selected Kedro audit facts."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import PurePosixPath
from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    from notebook_to_kedro.analysis.kedro_pipeline import DeclaredNode
    from notebook_to_kedro.generation.kedro.profiles import KedroArchitectureProfile
    from notebook_to_kedro.operations.kedro_audit import KedroAuditResult

_RULE_VERSION = "1.0"
_PREFIX = "KP001"
_DIRECTORY = "KP002"
_Status = Literal["compliant", "deviation", "unknown", "not_applicable"]


@dataclass(frozen=True, slots=True)
class _ProfileFinding:
    rule_id: str
    status: _Status
    expected: str | None
    observed: str | None
    reason: str
    line: int | None = None
    node_ordinal: int | None = None
    rule_version: str = _RULE_VERSION


@dataclass(frozen=True, slots=True)
class KedroAuditProfileResult:
    """Findings tied to one immutable audit snapshot and normalized profile."""

    profile: KedroArchitectureProfile
    pipeline_path: str
    pipeline_sha256: str
    factory: str
    findings: tuple[_ProfileFinding, ...]

    def to_dict(self) -> dict[str, object]:
        """Return detached evidence for the two scoped profile rules."""
        return {
            "schema_version": "1.0",
            "profile": self.profile.to_dict(),
            "profile_sha256": self.profile.sha256,
            "pipeline_path": self.pipeline_path,
            "pipeline_sha256": self.pipeline_sha256,
            "factory": self.factory,
            "scope": "explicit_node_names_and_standard_pipeline_directory",
            "findings": tuple(asdict(item) for item in self.findings),
        }


def _node_prefix(prefix: str, node: DeclaredNode) -> _ProfileFinding:
    status: _Status
    if node.name is None:
        status, reason = "unknown", "implicit_node_name"
    elif node.name.startswith(prefix):
        status, reason = "compliant", "prefix_matches"
    else:
        status, reason = "deviation", "prefix_differs"
    return _ProfileFinding(_PREFIX, status, prefix, node.name, reason, node.line, node.ordinal)


def _prefix_findings(audit: KedroAuditResult, prefix: str) -> tuple[_ProfileFinding, ...]:
    if not prefix:
        return (_ProfileFinding(_PREFIX, "not_applicable", None, None, "profile_has_no_prefix"),)
    findings = tuple(_node_prefix(prefix, node) for node in audit.nodes)
    if audit.candidate_nodes != len(audit.nodes):
        return (*findings, _ProfileFinding(_PREFIX, "unknown", prefix, None, "unresolved_nodes"))
    if not findings:
        return (_ProfileFinding(_PREFIX, "not_applicable", prefix, None, "no_node_declarations"),)
    return findings


def _directory_finding(path: str, expected: str) -> _ProfileFinding:
    match PurePosixPath(path).parts:
        case ("src", _, "pipelines", observed, "pipeline.py"):
            pass
        case _:
            return _ProfileFinding(_DIRECTORY, "unknown", expected, None, "nonstandard_path")
    if observed == expected:
        return _ProfileFinding(_DIRECTORY, "compliant", expected, observed, "directory_matches")
    return _ProfileFinding(_DIRECTORY, "deviation", expected, observed, "directory_differs")


def check_kedro_audit_profile(
    audit: KedroAuditResult, profile: KedroArchitectureProfile
) -> KedroAuditProfileResult:
    """Evaluate the selected declarations without rereading files or proposing corrections."""
    return KedroAuditProfileResult(
        profile,
        audit.pipeline.path,
        audit.pipeline.sha256,
        audit.factory,
        (
            *_prefix_findings(audit, profile.node_name_prefix),
            _directory_finding(audit.pipeline.path, profile.pipeline_name),
        ),
    )
