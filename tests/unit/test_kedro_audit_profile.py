"""Verify evidence, applicability and compatibility for selected profile checks."""

import json
from pathlib import Path

import pytest

from notebook_to_kedro import (
    KedroArchitectureProfile,
    KedroAuditRequest,
    audit_kedro_project,
    check_kedro_audit_profile,
    load_kedro_profile,
)
from notebook_to_kedro.cli import main

_ROOT = Path(__file__).resolve().parents[2]
_PROFILE = _ROOT / "examples/kedro_profiles/team_training.json"
_PIPELINE = Path("src/package/pipelines/training/pipeline.py")


def _project(root: Path, pipeline: Path, entries: str) -> KedroAuditRequest:
    request = KedroAuditRequest(root, pipeline)
    (root / pipeline.parent).mkdir(parents=True, exist_ok=True)
    (root / request.catalog.parent).mkdir(parents=True)
    (root / pipeline).write_text(
        "from kedro.pipeline import Pipeline, node\n"
        "from unknown_project import nodes\n"
        "def create_pipeline():\n"
        "    return Pipeline([\n"
        f"{entries}"
        "    ])\n",
        encoding="utf-8",
    )
    (root / request.catalog).write_text("{}", encoding="utf-8")
    (root / request.parameters).write_text("{}", encoding="utf-8")
    return request


def test_profile_check_retains_deviations_unknowns_and_source_identity(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    request = _project(
        tmp_path,
        _PIPELINE,
        "        node(nodes.load, None, 'data', name='ml_load'),\n"
        "        node(nodes.fit, 'data', 'model', name='fit'),\n"
        "        node(nodes.score, 'model', name=None, outputs='predictions'),\n"
        "        *other_nodes(),\n",
    )
    profile = load_kedro_profile(_PROFILE)
    audit = audit_kedro_project(request)

    def unexpected_open(*_args: object, **_kwargs: object) -> None:
        raise AssertionError("Profile checks must use the captured audit")

    monkeypatch.setattr(Path, "open", unexpected_open)
    result = check_kedro_audit_profile(audit, profile)
    rendered = result.to_dict()
    assert rendered["profile"] == profile.to_dict()
    assert rendered["profile_sha256"] == profile.sha256
    assert rendered["pipeline_sha256"] == audit.pipeline.sha256
    assert rendered["pipeline_path"] == _PIPELINE.as_posix()
    assert rendered["factory"] == "create_pipeline"
    assert [(f.rule_id, f.status, f.node_ordinal, f.line, f.reason) for f in result.findings] == [
        ("KP001", "compliant", 1, 5, "prefix_matches"),
        ("KP001", "deviation", 2, 6, "prefix_differs"),
        ("KP001", "unknown", 3, 7, "implicit_node_name"),
        ("KP001", "unknown", None, None, "unresolved_nodes"),
        ("KP002", "compliant", None, None, "directory_matches"),
    ]
    assert result.findings[1].observed == "fit"
    assert result.findings[1].expected == "ml_"
    assert {f.rule_version for f in result.findings} == {"1.0"}
    assert rendered == check_kedro_audit_profile(audit, profile).to_dict()


@pytest.mark.parametrize(
    ("path", "status", "observed"),
    [
        ("pipeline.py", "unknown", None),
        ("other/pkg/pipelines/training/pipeline.py", "unknown", None),
        ("src/pkg/custom/training/pipeline.py", "unknown", None),
        ("src/pkg/pipelines/training/custom.py", "unknown", None),
        ("src/pkg/pipelines/prepare/pipeline.py", "deviation", "prepare"),
    ],
)
def test_pipeline_directory_rule_requires_the_standard_layout(
    tmp_path: Path, path: str, status: str, observed: str | None
) -> None:
    request = _project(tmp_path, Path(path), "")
    audit = audit_kedro_project(request)
    profile = load_kedro_profile(_PROFILE)
    prefix, directory = check_kedro_audit_profile(audit, profile).findings
    assert prefix.status == "not_applicable"
    assert prefix.reason == "no_node_declarations"
    assert directory.status == status
    assert directory.observed == observed
    assert directory.expected == "training"


def test_empty_prefix_applies_no_naming_constraint(tmp_path: Path) -> None:
    request = _project(tmp_path, _PIPELINE, "        node(nodes.train, None, 'data'),\n")
    audit = audit_kedro_project(request)
    profile = KedroArchitectureProfile("example.empty", "1.0.0", "training")
    prefix, directory = check_kedro_audit_profile(audit, profile).findings
    assert prefix.status == "not_applicable"
    assert prefix.reason == "profile_has_no_prefix"
    assert directory.status == "compliant"


def test_cli_profile_is_opt_in_and_only_adds_findings(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    request = _project(
        tmp_path, _PIPELINE, "        node(nodes.train, None, 'data', name='fit'),\n"
    )
    before = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    args = ["project", "audit-kedro", str(tmp_path), "--pipeline", str(request.pipeline)]
    assert main(args) == 0
    original = json.loads(capsys.readouterr().out)
    assert "profile_check" not in original
    assert main([*args, "--architecture-profile", str(_PROFILE)]) == 0
    payload = json.loads(capsys.readouterr().out)
    profile_check = payload.pop("profile_check")
    result = check_kedro_audit_profile(audit_kedro_project(request), load_kedro_profile(_PROFILE))
    assert profile_check == json.loads(json.dumps(result.to_dict()))
    assert payload == original
    assert {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()} == before


def test_invalid_profile_is_refused_before_inspection(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    profile = tmp_path / "profile.json"
    profile.write_text("{}", encoding="utf-8")
    assert (
        main(
            [
                "project",
                "audit-kedro",
                str(tmp_path),
                "--pipeline",
                "absent.py",
                "--architecture-profile",
                str(profile),
            ]
        )
        == 1
    )
    message = capsys.readouterr()
    assert "profile requires" in message.err
    assert not message.out
