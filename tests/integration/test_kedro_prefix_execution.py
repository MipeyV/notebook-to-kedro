"""Check equivalent outputs for a trusted synthetic pipeline after prefixing names."""

from pathlib import Path
from typing import Any

import pytest
from kedro.io import DataCatalog, MemoryDataset
from kedro.runner import SequentialRunner

from notebook_to_kedro import KedroArchitectureProfile, KedroPrefixRequest, plan_kedro_node_prefix

pytestmark = pytest.mark.integration

_SOURCE = """from operator import abs, neg
from kedro.pipeline import Pipeline, node

def create_pipeline():
    return Pipeline([
        node(neg, "input", "negative", name="negate"),
        node(abs, "negative", "result", name="absolute"),
    ])
"""


def test_prefix_candidate_keeps_pipeline_outputs_and_bindings(tmp_path: Path) -> None:
    filename = Path("pipeline.py")
    (tmp_path / filename).write_text(_SOURCE, encoding="utf-8")
    profile = KedroArchitectureProfile("example.prefix", "1.0.0", "training", "ml_")
    plan = plan_kedro_node_prefix(KedroPrefixRequest(tmp_path, filename, profile))
    results = []
    for source in (_SOURCE, plan.candidate_source):
        namespace: dict[str, Any] = {}
        exec(compile(source, filename.as_posix(), "exec"), namespace)
        pipeline = namespace["create_pipeline"]()
        catalog = DataCatalog({"input": MemoryDataset(7), "result": MemoryDataset()})
        SequentialRunner().run(pipeline, catalog)
        results.append((catalog.load("result"), pipeline.inputs(), pipeline.outputs()))
    assert results == [(7, {"input"}, {"result"})] * 2
