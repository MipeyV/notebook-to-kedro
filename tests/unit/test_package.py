"""Package metadata tests."""

import tomllib
from pathlib import Path

from notebook_to_kedro import (
    PlannerMode,
    __version__,
    analyze_notebook_path,
    create_semantic_planner,
    generate_kedro_project,
    plan_notebook_path,
    render_conversion_report,
    validate_conversion_plan,
)


def test_package_exposes_version() -> None:
    """The public API reports the version declared for the distribution."""
    pyproject = Path(__file__).resolve().parents[2] / "pyproject.toml"
    metadata = tomllib.loads(pyproject.read_text(encoding="utf-8"))
    assert __version__ == metadata["project"]["version"]


def test_package_exposes_public_analysis_api() -> None:
    """The package root exposes the notebook path analysis entrypoint."""
    assert analyze_notebook_path.__name__ == "analyze_notebook_path"
    assert callable(analyze_notebook_path)


def test_package_exposes_public_planning_api() -> None:
    """The package root exposes the notebook path planning entrypoint."""
    assert plan_notebook_path.__name__ == "plan_notebook_path"
    assert callable(plan_notebook_path)


def test_package_exposes_public_generation_api() -> None:
    """The package root exposes the Kedro generation entrypoint."""
    assert generate_kedro_project.__name__ == "generate_kedro_project"
    assert callable(generate_kedro_project)


def test_package_exposes_public_reporting_api() -> None:
    """The package root exposes the conversion report renderer."""
    assert render_conversion_report.__name__ == "render_conversion_report"
    assert callable(render_conversion_report)


def test_package_exposes_public_plan_validation_api() -> None:
    """The package root exposes the conversion plan validation entrypoint."""
    assert validate_conversion_plan.__name__ == "validate_conversion_plan"
    assert callable(validate_conversion_plan)


def test_package_exposes_planner_selection_api() -> None:
    """The package root exposes explicit planner construction."""
    assert PlannerMode.DETERMINISTIC.value == "deterministic"
    assert create_semantic_planner.__name__ == "create_semantic_planner"
    assert callable(create_semantic_planner)
