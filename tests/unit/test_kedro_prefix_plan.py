"""Verify exact prefix previews, snapshot binding and disjoint review export."""

import codecs
import hashlib
import json
from dataclasses import replace
from pathlib import Path

import pytest

from notebook_to_kedro import (
    KedroArchitectureProfile,
    KedroPrefixRequest,
    export_kedro_node_prefix,
    plan_kedro_node_prefix,
)
from notebook_to_kedro.cli import main
from notebook_to_kedro.exceptions import LocalOperationError, ProjectGenerationError
from notebook_to_kedro.operations import kedro_prefix_plan
from notebook_to_kedro.operations.kedro_audit import MAX_AUDIT_FILE_BYTES

_PROFILE = KedroArchitectureProfile("example.team", "1.0.0", "training", "ml_")
_HEADER = (
    "from kedro.pipeline import Pipeline, node\n"
    "from application import nodes\n"
    "def create_pipeline():\n"
    "    return Pipeline([\n"
)
_ENTRIES = (
    """        node(nodes.évaluer, None, "data", name="load"),  # naïve example\n"""
    """        node(nodes.fit, "data", "model", name='fit'),\n"""
    """        node(nodes.save, "model", None, name="ml_save"),\n"""
)


def _request(root: Path, entries: str = _ENTRIES) -> KedroPrefixRequest:
    root.mkdir()
    request = KedroPrefixRequest(root, Path("pipeline.py"), _PROFILE)
    (root / request.pipeline).write_text(
        _HEADER + entries + "    ])\n", encoding="utf-8", newline="\n"
    )
    return request


@pytest.mark.parametrize("encoding", ["utf-8", "utf-8-sig"])
def test_preview_preserves_every_other_byte_and_is_idempotent(
    tmp_path: Path, encoding: str
) -> None:
    request = _request(tmp_path / "source")
    pipeline = request.project_root / request.pipeline
    before = pipeline.read_text(encoding="utf-8").replace("\n", "\r\n").encode(encoding)
    pipeline.write_bytes(before)
    plan = plan_kedro_node_prefix(request)
    expected = before.replace(b'name="load"', b'name="ml_load"').replace(
        b"name='fit'", b"name='ml_fit'"
    )
    assert plan.candidate_source.encode("utf-8") == expected
    assert plan.source_sha256 == hashlib.sha256(before).hexdigest()
    assert plan.candidate_sha256 == hashlib.sha256(expected).hexdigest()
    assert [(item.node_ordinal, item.line, item.before, item.after) for item in plan.changes] == [
        (1, 5, "load", "ml_load"),
        (2, 6, "fit", "ml_fit"),
    ]
    assert plan.diff.startswith("--- a/pipeline.py\n+++ b/pipeline.py\n")
    assert 'name="ml_load"' in plan.diff
    assert "scope" in plan.to_dict()
    assert plan.to_dict() == plan_kedro_node_prefix(request).to_dict()
    assert pipeline.read_bytes() == before
    destination = tmp_path / "review"
    files = export_kedro_node_prefix(request, destination, approved_sha256=plan.sha256)
    assert {file.relative_to(destination).as_posix() for file in files} == {
        "plan.json",
        "changes.diff",
        "candidate/pipeline.py",
    }
    assert (destination / "candidate/pipeline.py").read_bytes() == expected
    assert (destination / "changes.diff").read_bytes() == plan.diff.encode("utf-8")
    assert json.loads((destination / "plan.json").read_bytes()) == json.loads(
        json.dumps(plan.to_dict())
    )
    assert pipeline.read_bytes() == before
    reviewed = replace(request, project_root=destination / "candidate")
    second = plan_kedro_node_prefix(reviewed)
    assert second.to_dict()["status"] == "no_changes"
    assert not second.diff
    assert second.source_sha256 == second.candidate_sha256 == plan.candidate_sha256
    with pytest.raises(LocalOperationError, match="no name changes"):
        export_kedro_node_prefix(reviewed, tmp_path / "second", approved_sha256=second.sha256)
    with pytest.raises(ProjectGenerationError, match="already exists"):
        export_kedro_node_prefix(request, destination, approved_sha256=plan.sha256)
    assert not (tmp_path / "second").exists()


@pytest.mark.parametrize(
    ("entries", "message"),
    [
        ("        *build_dynamic(),\n", "Unresolved pipeline"),
        ("        node(nodes.load, None, 'data'),\n", "simple explicit name"),
        ("        node(nodes.load, None, 'data', name='bad name'),\n", "simple explicit name"),
        ("        node(nodes.load, None, 'data', name='a' 'b'),\n", "simple string literal"),
        ("        node(nodes.load, None, 'data', name=(\n'ab'\n'cd')),\n", "simple string literal"),
        ("        node(nodes.load, None, 'data', name=r'load'),\n", "simple string literal"),
        ("        node(nodes.load, None, 'data', name='" + "a" * 255 + "'),\n", "name length"),
        (_ENTRIES.replace('name="ml_save"', 'name="load"'), "names collide"),
        (_ENTRIES.replace('name="ml_save"', 'name="ml_load"'), "names collide"),
    ],
)
def test_unsupported_or_colliding_names_block_before_publication(
    tmp_path: Path, entries: str, message: str
) -> None:
    request = _request(tmp_path / "source", entries)
    destination = tmp_path / "review"
    with pytest.raises(LocalOperationError, match=message):
        export_kedro_node_prefix(request, destination, approved_sha256="unused")
    assert not destination.exists()


def test_stale_source_or_profile_rejects_review_hash(tmp_path: Path) -> None:
    request = _request(tmp_path / "source")
    pipeline = request.project_root / request.pipeline
    before = pipeline.read_bytes()
    plan = plan_kedro_node_prefix(request)
    output = tmp_path / "review"
    unrelated_profile = replace(request.profile, profile_version="2.0.0")
    with pytest.raises(LocalOperationError, match="hash does not match"):
        export_kedro_node_prefix(
            replace(request, profile=unrelated_profile), output, approved_sha256=plan.sha256
        )
    pipeline.write_bytes(before + b"# source changed\n")
    with pytest.raises(LocalOperationError, match="hash does not match"):
        export_kedro_node_prefix(request, output, approved_sha256=plan.sha256)
    assert not output.exists()
    assert pipeline.read_bytes() == before + b"# source changed\n"


def test_refuse_overlapping_and_linked_destinations(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    request = _request(tmp_path / "source")
    plan = plan_kedro_node_prefix(request)
    inner = request.project_root / "review"
    for output in (request.project_root, inner, tmp_path):
        with pytest.raises(LocalOperationError, match="disjoint"):
            export_kedro_node_prefix(request, output, approved_sha256=plan.sha256)
    output = tmp_path / "link"
    is_symlink = Path.is_symlink
    monkeypatch.setattr(Path, "is_symlink", lambda path: path == output or is_symlink(path))
    with pytest.raises(LocalOperationError, match="symbolic link"):
        export_kedro_node_prefix(request, output, approved_sha256=plan.sha256)

    resolve = Path.resolve

    def broken(path: Path, *, strict: bool = False) -> Path:
        if path == tmp_path / "unresolvable":
            raise OSError("Unresolvable path")
        return resolve(path, strict=strict)

    monkeypatch.setattr(Path, "resolve", broken)
    with pytest.raises(LocalOperationError, match="Cannot resolve"):
        export_kedro_node_prefix(request, tmp_path / "unresolvable", approved_sha256=plan.sha256)
    assert not inner.exists()


def test_invalid_selections_and_candidate_budget(tmp_path: Path) -> None:
    request = _request(tmp_path / "source")
    pipeline = request.project_root / request.pipeline
    for broken, message in (
        (
            replace(request, profile=replace(_PROFILE, node_name_prefix="")),
            "profile with a node prefix",
        ),
        (replace(request, factory="return"), "Python identifier"),
        (replace(request, project_root=tmp_path / "missing"), "project directory"),
        (replace(request, project_root=pipeline), "project directory"),
        (replace(request, pipeline=Path("missing.py")), "Cannot read"),
    ):
        with pytest.raises(LocalOperationError, match=message):
            plan_kedro_node_prefix(broken)
    before = pipeline.read_bytes()
    pipeline.write_bytes(before + b"#" * (MAX_AUDIT_FILE_BYTES - len(before)))
    with pytest.raises(LocalOperationError, match="Candidate exceeds"):
        plan_kedro_node_prefix(request)
    pipeline.write_bytes(codecs.BOM_UTF8 + b"\xff")
    with pytest.raises(LocalOperationError, match="UTF-8"):
        plan_kedro_node_prefix(request)


def test_candidate_reconstruction_guards_unchanged_wiring(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    request = _request(tmp_path / "source")
    candidate = plan_kedro_node_prefix(request).candidate_source

    def wrong(*_args: object) -> bytes:
        return candidate.replace('None, "data"', 'None, "other"').encode("utf-8")

    monkeypatch.setattr(kedro_prefix_plan, "_candidate", wrong)
    with pytest.raises(LocalOperationError, match="beyond the name"):
        plan_kedro_node_prefix(request)


def test_cli_read_only_preview_then_review_bound_export(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    request = _request(tmp_path / "source")
    profile = tmp_path / "profile.json"
    profile.write_text(request.profile.to_json(), encoding="utf-8")
    args = [
        str(request.project_root),
        "--pipeline",
        str(request.pipeline),
        "--architecture-profile",
        str(profile),
    ]
    assert main(["project", "plan-kedro-prefix", *args]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["status"] == "changes_proposed"
    output = tmp_path / "review"
    assert (
        main(
            [
                "project",
                "export-kedro-prefix",
                *args,
                "--output",
                str(output),
                "--approved-sha256",
                payload["plan_sha256"],
            ]
        )
        == 0
    )
    result = json.loads(capsys.readouterr().out)
    assert result["status"] == "review_exported"
    assert len(result["files"]) == 3
