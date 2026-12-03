"""Verify bounded static reconstruction and report uncertainty at unsupported boundaries."""

from __future__ import annotations

import ast
import hashlib
import importlib
import io
import json
import shutil
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

import pytest

from notebook_to_kedro import (
    GenerateRequest,
    KedroAuditRequest,
    audit_kedro_project,
    load_local_project_configuration,
    run_local_operation,
)
from notebook_to_kedro.analysis.kedro_config import inspect_kedro_config
from notebook_to_kedro.analysis.kedro_pipeline import MAX_NODES, inspect_kedro_factory
from notebook_to_kedro.cli import main
from notebook_to_kedro.exceptions import LocalOperationError
from notebook_to_kedro.operations.kedro_audit import MAX_AUDIT_FILE_BYTES

_IMPORTS = "from kedro.pipeline import Pipeline as Build, node as step\n"
_PIPELINE = '''"""Static audit fixture."""
from kedro.pipeline import Pipeline as Build, node as step
from never_import_this_application import nodes

def create_pipeline(**kwargs: object) -> Build:
    """Return one pipeline."""
    return Build([
        step(nodes.clean, ["raw", "params:model.margin"], "cleaned", name="clean"),
        step(func=nodes.train, inputs={"features": "cleaned", "settings": "parameters"},
             outputs={"model": "fitted_model"}, name="train"),
        step(nodes.check, ["fitted_model", "unlisted", "params:unknown"], None, name=None),
        step(nodes.seed, None, "seeded"),
    ])
'''


@pytest.fixture
def request_files(tmp_path: Path) -> KedroAuditRequest:
    request = KedroAuditRequest(tmp_path, Path("src/pipeline.py"))
    (tmp_path / request.pipeline.parent).mkdir()
    (tmp_path / request.catalog.parent).mkdir(parents=True)
    (tmp_path / request.pipeline).write_text(_PIPELINE, encoding="utf-8")
    (tmp_path / request.catalog).write_text(
        "raw:\n  type: pandas.CSVDataset\n  filepath: SECRET.csv\n"
        "fitted_model:\n  credentials: '${oc.env:DO_NOT_LOOK_UP}'\n",
        encoding="utf-8",
    )
    (tmp_path / request.parameters).write_text(
        "model:\n  margin: 0.1\n  private_token: SECRET_VALUE\n", encoding="utf-8"
    )
    return request


def test_audit_has_stable_locations_and_edges_without_runtime_imports(
    request_files: KedroAuditRequest, capsys: pytest.CaptureFixture[str]
) -> None:
    root = request_files.project_root
    before = {file: file.read_bytes() for file in root.rglob("*") if file.is_file()}
    report = audit_kedro_project(request_files).to_dict()
    assert report["status"] == "inspected"
    assert report["execution_status"] == "not_run"
    assert report["candidate_nodes"] == 4
    assert report["pipeline"] == {
        "path": "src/pipeline.py",
        "sha256": hashlib.sha256(before[root / request_files.pipeline]).hexdigest(),
        "size": len(before[root / request_files.pipeline]),
    }
    assert report["edges"] == (
        {"producer": 1, "consumer": 2, "dataset": "cleaned"},
        {"producer": 2, "consumer": 3, "dataset": "fitted_model"},
    )
    payload = json.loads(json.dumps(report))
    assert payload["nodes"][0] == {
        "ordinal": 1,
        "name": "clean",
        "callable": "nodes.clean",
        "line": 8,
        "inputs": ["raw", "params:model.margin"],
        "outputs": ["cleaned"],
    }
    assert payload["parameters"]["names"] == [
        ["model", 1],
        ["model.margin", 2],
        ["model.private_token", 3],
    ]
    assert payload["references"][1]["declaration_line"] == 2
    assert payload["references"][1]["selected_config"] == "declared"
    assert payload["references"][4]["selected_config"] == "parameter_collection"
    assert {(d["code"], d["line"]) for d in payload["diagnostics"]} == {
        ("KA005", 11),
        ("KA006", 11),
    }
    assert "SECRET" not in json.dumps(payload)
    args = ["project", "audit-kedro", str(root), "--pipeline", str(request_files.pipeline)]
    assert main(args) == 0
    first = capsys.readouterr().out
    assert main(args) == 0
    assert capsys.readouterr().out == first
    assert json.loads(first) == payload
    assert {file: file.read_bytes() for file in root.rglob("*") if file.is_file()} == before


def test_partial_pipeline_does_not_claim_missing_producer(request_files: KedroAuditRequest) -> None:
    path = request_files.project_root / request_files.pipeline
    path.write_text(
        _IMPORTS + "def create_pipeline():\n"
        "    return Build([*build_nodes(), step(task, 'possibly_produced', None)])\n",
        encoding="utf-8",
    )
    result = audit_kedro_project(request_files)
    assert result.to_dict()["status"] == "partial"
    assert result.candidate_nodes == 2
    assert [node.ordinal for node in result.nodes] == [2]
    assert {diag.code for diag in result.diagnostics} == {"KA002"}


def test_ambiguous_producer_is_not_used_for_an_edge(request_files: KedroAuditRequest) -> None:
    path = request_files.project_root / request_files.pipeline
    path.write_text(
        _IMPORTS + "def create_pipeline():\n"
        "    return Build([step(a, None, 'shared', name='duplicate'), "
        "step(b, None, 'shared', name='duplicate'), step(c, 'shared', None)])\n",
        encoding="utf-8",
    )
    result = audit_kedro_project(request_files)
    assert not result.edges
    assert [diag.code for diag in result.diagnostics] == ["KA007"] * 3


def test_config_patterns_and_absence_leave_lookups_unknown(
    request_files: KedroAuditRequest,
) -> None:
    (request_files.project_root / request_files.catalog).write_text(
        '"{prefix}_data": {type: MemoryDataset}\n', encoding="utf-8"
    )
    (request_files.project_root / request_files.parameters).unlink()
    result = audit_kedro_project(request_files)
    assert result.to_dict()["status"] == "partial"
    assert result.catalog.status == "partial"
    assert result.parameters.status == "absent"
    assert all(
        ref.selected_config in ("unknown", "parameter_collection") for ref in result.references
    )
    assert {diag.code for diag in result.diagnostics} == {"KA004"}


@pytest.mark.parametrize(
    "source",
    [
        "def syntax error",
        "\0",
        "import os\nraise RuntimeError('must never execute')",
        "unexpected_call()\n",
        "from elsewhere import *\n",
        "import nodes\nimport other as nodes\n",
        "import create_pipeline",
        "import nodes",
        _IMPORTS + "def create_pipeline(): pass",
        _IMPORTS + "def create_pipeline(x): return Build([])",
        _IMPORTS + "def create_pipeline(x, /): return Build([])",
        _IMPORTS + "def create_pipeline(*args): return Build([])",
        _IMPORTS + "def create_pipeline(*, x): return Build([])",
        _IMPORTS + "def create_pipeline(**Build): return Build([])",
        _IMPORTS + "@decorator\ndef create_pipeline(): return Build([])",
        _IMPORTS + "def create_pipeline():\n    a = []\n    return Build(a)",
        _IMPORTS + "def create_pipeline(): return",
        _IMPORTS + "def create_pipeline(): return other.Build([])",
        _IMPORTS + "def create_pipeline(): return fake([])",
        _IMPORTS + "def create_pipeline(): return Build([], namespace='custom')",
        _IMPORTS + "def create_pipeline(): return Build([a for a in b])",
        _IMPORTS + "def create_pipeline(): return Build([" + "a," * (MAX_NODES + 1) + "])",
        "from .kedro.pipeline import Pipeline as Build\ndef create_pipeline(): return Build([])",
        "from fake import Pipeline as Build\ndef create_pipeline(): return Build([])",
        "from kedro.pipeline import unrelated as Build\ndef create_pipeline(): return Build([])",
    ],
)
def test_unresolved_module_and_factory_never_infer_node_count(source: str) -> None:
    result = inspect_kedro_factory(source, "create_pipeline")
    assert result.nodes == ()
    assert result.candidates is None
    assert len(result.unresolved) == 1
    assert result.unresolved[0][0] >= 1


def test_python_recursion_limit_reports_unresolved(monkeypatch: pytest.MonkeyPatch) -> None:
    def too_deep(_source: str) -> ast.Module:
        raise RecursionError

    monkeypatch.setattr(ast, "parse", too_deep)
    result = inspect_kedro_factory("expression", "create_pipeline")
    assert result.candidates is None
    assert result.unresolved == ((1, "Python nesting limit exceeded"),)


@pytest.mark.parametrize(
    "expression",
    [
        "1",
        "module.step(a, None, 'out')",
        "factory(a, None, 'out')",
        "step(a, None, 'out', 'name', 'extra')",
        "step(a, None, 'out', 'name')",
        "step(a, ('in',), 'out')",
        "step(a, inputs=None, **options)",
        "step(a, None, 'out', func=b)",
        "step(a, None)",
        "step(a, {'x': 'in', **more}, 'out')",
        "step(a, {'x': 'in', 'x': 'other'}, 'out')",
        "step(a, {field: 'in'}, 'out')",
        "step(a, ['in'] * 2, 'out')",
        "step(a, [" + "'in'," * (MAX_NODES + 1) + "], 'out')",
        "step(a, ['in@csv'], 'out')",
        "step(a, '', 'out')",
        "step(a, ' in', 'out')",
        "step(a, 'in\\n', 'out')",
        "step(a, '" + "x" * 257 + "', 'out')",
        "step(a, 2, 'out')",
        "step(a, dataset, 'out')",
        "step(a, None, 'parameters')",
        "step(a, None, 'params:x')",
        "step(factory(), None, 'out')",
        "step(a, None, 'out', name=dynamic)",
    ],
)
def test_unsupported_node_preserves_other_declared_nodes(expression: str) -> None:
    result = inspect_kedro_factory(
        _IMPORTS + f"def create_pipeline(): return Build([{expression}, step(b, None, 'ok')])",
        "create_pipeline",
    )
    assert result.candidates == 2
    assert [node.ordinal for node in result.nodes] == [2]
    assert len(result.unresolved) == 1


@pytest.mark.parametrize(
    ("source", "message"),
    [
        ("a: &alias {b: 1}\n", "anchors"),
        ("a: *alias\n", "anchors"),
        ("a: !!str value\n", "tags"),
        ("%YAML 1.1\n---\na: 1\n", "directives"),
        ("a: " + "[" * 40 + "0" + "]" * 40, "nesting"),
        ("a: [" + "0," * 8192 + "]", "event limit"),
        ("a: [\n", "Invalid"),
        ("---\na: 1\n---\nb: 2", "Invalid"),
        ("[a, b]", "mapping"),
    ],
)
def test_yaml_config_structure_and_budget_limits(source: str, message: str) -> None:
    result = inspect_kedro_config(source, parameters=True)
    assert not result.names
    assert message in result.unresolved[0][1]


def test_yaml_keys_and_ambiguous_descendants_are_accounted() -> None:
    result = inspect_kedro_config(
        "model: {depth: 2}\nmodel: {depth: 3}\n"
        "tuning.depth: 8\ntuning: {depth: 9}\n"
        "other: 3\n_private: 4\ntrue: 5\n? [a, b]\n: 6\n"
        "'': 7\n' lead': 8\n\"non\\nprint\": 9\n'" + "x" * 257 + "': 10\n",
        parameters=True,
    )
    assert result.names == (("other", 5), ("tuning", 4))
    assert len(result.unresolved) == 10
    assert inspect_kedro_config("", parameters=False).names == ()
    duplicate = inspect_kedro_config("raw: {type: MemoryDataset}\nraw: scalar", parameters=False)
    assert not duplicate.names
    assert len(duplicate.unresolved) == 2


def test_yaml_error_without_location_suppresses_parser_payload(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    yaml = importlib.import_module("yaml")

    def fail(source: str, *, Loader: object) -> None:  # noqa: N803 - matches optional parser API
        assert source
        assert Loader is yaml.SafeLoader
        raise yaml.YAMLError("secret values must not be reported")

    monkeypatch.setattr(yaml, "parse", fail)
    assert inspect_kedro_config("{}", parameters=False).unresolved == (
        (1, "Invalid or unsupported YAML document"),
    )


@pytest.mark.parametrize("missing", ["yaml", "yaml_dependency"])
def test_yaml_extra_is_loaded_only_at_use(monkeypatch: pytest.MonkeyPatch, missing: str) -> None:
    def unavailable(name: str) -> None:
        assert name == "yaml"
        raise ModuleNotFoundError(name=missing)

    monkeypatch.setattr(importlib, "import_module", unavailable)
    if missing == "yaml":
        with pytest.raises(LocalOperationError, match=r"notebook-to-kedro\[kedro-audit\]"):
            inspect_kedro_config("{}", parameters=False)
    else:
        with pytest.raises(ModuleNotFoundError):
            inspect_kedro_config("{}", parameters=False)


@pytest.mark.parametrize(
    "invalid", ["../outside.py", "wrong.yaml", "C:outside.py", "a:stream.py", "bad. /x.py"]
)
def test_invalid_file_selections_are_refused(
    request_files: KedroAuditRequest, invalid: str
) -> None:
    with pytest.raises(LocalOperationError, match="KA001"):
        audit_kedro_project(replace(request_files, pipeline=Path(invalid)))


def test_path_refusals_and_cli_errors(
    request_files: KedroAuditRequest, capsys: pytest.CaptureFixture[str]
) -> None:
    root = request_files.project_root
    path = root / request_files.pipeline
    for request in (
        replace(request_files, factory="return"),
        replace(request_files, factory="not-a-name"),
        replace(request_files, catalog=request_files.parameters),
        replace(request_files, project_root=path),
        replace(request_files, pipeline=path),
        replace(request_files, pipeline=Path("absent.py")),
    ):
        with pytest.raises(LocalOperationError, match="KA001"):
            audit_kedro_project(request)
    (root / "dir.py").mkdir()
    with pytest.raises(LocalOperationError, match="regular"):
        audit_kedro_project(replace(request_files, pipeline=Path("dir.py")))
    path.write_bytes(b"\xff")
    assert (
        main(["project", "audit-kedro", str(root), "--pipeline", str(request_files.pipeline)]) == 1
    )
    assert "KA001" in capsys.readouterr().err
    path.write_bytes(b" " * (MAX_AUDIT_FILE_BYTES + 1))
    with pytest.raises(LocalOperationError, match="bounded"):
        audit_kedro_project(request_files)


def test_file_growth_is_bounded(
    request_files: KedroAuditRequest, monkeypatch: pytest.MonkeyPatch
) -> None:
    def grows(path: Path, mode: str) -> io.BytesIO:
        assert path == request_files.project_root / request_files.pipeline
        assert mode == "rb"
        return io.BytesIO(b" " * (MAX_AUDIT_FILE_BYTES + 1))

    monkeypatch.setattr(Path, "open", grows)
    with pytest.raises(LocalOperationError, match="byte limit"):
        audit_kedro_project(request_files)


def test_audit_actual_generated_project(tmp_path: Path) -> None:
    root = Path(__file__).resolve().parents[2]
    case = tmp_path / "case"
    shutil.copytree(root / "examples/banking_insurance/credit_default", case)
    config = load_local_project_configuration(case / "project.json")
    project = case / "generated"
    run_local_operation(GenerateRequest(config, project))
    pipeline = Path("src/credit_default/pipelines/notebook_pipeline/pipeline.py")
    result = audit_kedro_project(KedroAuditRequest(project, pipeline))
    assert result.to_dict()["status"] == "inspected", result.diagnostics
    assert result.candidate_nodes == len(result.nodes) > 1
    assert result.edges
    assert not result.diagnostics


def test_detected_reparse_point_is_not_read(
    request_files: KedroAuditRequest, monkeypatch: pytest.MonkeyPatch
) -> None:
    lstat = Path.lstat

    def flagged(path: Path) -> object:
        if path == request_files.project_root / request_files.pipeline.parent:
            return SimpleNamespace(st_mode=0, st_file_attributes=0x400)
        return lstat(path)

    monkeypatch.setattr(Path, "lstat", flagged)
    with pytest.raises(LocalOperationError, match="reparse points"):
        audit_kedro_project(request_files)
