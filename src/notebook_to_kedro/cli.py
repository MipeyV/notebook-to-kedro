"""Command-line interface for Notebook to Kedro."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import TYPE_CHECKING

from notebook_to_kedro.api import (
    analyze_functional_blocks_path,
    analyze_notebook_path,
    capture_workflow_provenance,
    create_semantic_planner,
    generate_functional_kedro_project,
    generate_kedro_project,
    load_functional_workflow_configuration,
    load_kedro_profile,
    load_notebook_regression_contract,
    load_notebook_type_contract,
    load_workflow_preparation_definition,
    load_workflow_regression_contract,
    plan_functional_workflow_path,
    plan_notebook_path,
    prepare_functional_workflow,
    render_conversion_report,
    render_workflow_preparation,
    validate_conversion_plan,
)
from notebook_to_kedro.evaluation import (
    BehavioralBenchmarkConfiguration,
    BehavioralExecutionConfig,
    CorpusBoundCodeBenchmarkArtifact,
    CorpusBoundCodeBenchmarkReport,
    NodeBodyBenchmarkReport,
    behavioral_benchmark_artifact_sha256,
    collect_environment_provenance,
    compare_behavioral_benchmark_artifacts,
    compare_generation_formats,
    compare_node_body_benchmark_artifacts,
    corpus_bound_code_artifact_sha256,
    create_behavioral_benchmark_artifact,
    create_corpus_bound_code_artifact,
    create_node_body_benchmark_artifact,
    create_response_capture,
    load_behavioral_benchmark_artifact,
    load_behavioral_corpus,
    load_corpus_bound_code_artifact,
    load_node_body_benchmark_artifact,
    load_node_code_corpus,
    load_planning_corpus,
    load_response_capture,
    node_body_benchmark_artifact_sha256,
    planning_benchmark_to_json,
    recover_response_capture,
    replay_behavioral_benchmark,
    replay_corpus_bound_code_benchmark,
    replay_node_body_benchmark,
    response_capture_summary,
    run_behavioral_code_benchmark,
    run_corpus_bound_code_benchmark,
    run_node_body_benchmark,
    run_planning_benchmark,
    write_behavioral_benchmark_artifact,
    write_corpus_bound_code_artifact,
    write_json_exclusive,
    write_node_body_benchmark_artifact,
)
from notebook_to_kedro.exceptions import (
    BehavioralBenchmarkArtifactError,
    ConversionPlanValidationError,
    FunctionalSourceError,
    LocalOperationError,
    NotebookLoadError,
    PlannerConfigurationError,
    PlanningBenchmarkError,
    ProjectGenerationError,
)
from notebook_to_kedro.generation.code import OllamaNodeBodyProvider, OllamaNodeCodeProvider
from notebook_to_kedro.operations import (
    GenerateRequest,
    InspectRequest,
    PlanRequest,
    load_effort_declaration,
    load_local_project_configuration,
    measure_local_operation,
    prepare_effort_comparison,
    run_local_operation,
    summarize_conversion_measurements,
)
from notebook_to_kedro.operations.kedro_audit import KedroAuditRequest, audit_kedro_project
from notebook_to_kedro.operations.kedro_audit_profile import check_kedro_audit_profile
from notebook_to_kedro.operations.kedro_prefix_plan import (
    KedroPrefixRequest,
    export_kedro_node_prefix,
    plan_kedro_node_prefix,
)
from notebook_to_kedro.operations.validation_cli import add_validation_parsers, validation_cli
from notebook_to_kedro.semantic import (
    DEFAULT_OLLAMA_BASE_URL,
    DEFAULT_OLLAMA_TIMEOUT_SECONDS,
    PlannerMode,
)

if TYPE_CHECKING:
    from collections.abc import Sequence

    from notebook_to_kedro.evaluation import (
        BehavioralBenchmarkProvenance,
        BehavioralCase,
        NodeCodeCase,
        ResponseCaptureProvider,
    )
    from notebook_to_kedro.ir import ConversionPlan

ERROR_EXIT_CODE = 1


def main(argv: list[str] | None = None) -> int:
    """Run the Notebook to Kedro command-line interface."""
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        handlers = {
            "project": _project_operation,
            "prepare-workflow": _prepare_workflow,
            "capture-workflow-provenance": _capture_workflow_provenance,
            "inspect-blocks": _functional_workflow,
            "plan-workflow": _functional_workflow,
            "generate-workflow": _functional_workflow,
            "plan": _plan,
            "generate": _generate,
            "benchmark": _benchmark,
            "behavioral-benchmark": _behavioral_benchmark,
        }
        if args.command in handlers:
            return handlers[args.command](args)
    except (
        BehavioralBenchmarkArtifactError,
        ConversionPlanValidationError,
        FunctionalSourceError,
        NotebookLoadError,
        PlannerConfigurationError,
        PlanningBenchmarkError,
        ProjectGenerationError,
        LocalOperationError,
    ) as error:
        sys.stderr.write(f"Error: {error}\n")
        return ERROR_EXIT_CODE
    parser.error("missing command")


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="notebook-to-kedro",
        description="Analyze structured notebooks and render Kedro conversion plans.",
    )
    subparsers = parser.add_subparsers(dest="command")
    _add_source_parsers(subparsers)
    _add_workflow_parsers(subparsers)
    _add_project_parser(subparsers)
    benchmark_parser = subparsers.add_parser(
        "benchmark",
        help="compare planners over a reviewed planning corpus",
    )
    benchmark_parser.add_argument(
        "corpus", type=Path, help="directory containing reviewed planning case JSON files"
    )
    benchmark_parser.add_argument(
        "--project-root", type=Path, default=Path(), help="root used to resolve case notebook paths"
    )
    benchmark_parser.add_argument(
        "--planners",
        type=PlannerMode,
        choices=tuple(PlannerMode),
        nargs="+",
        default=(PlannerMode.DETERMINISTIC,),
        help="planning modes to compare (default: deterministic)",
    )
    _add_ollama_arguments(benchmark_parser)
    _add_behavioral_parsers(subparsers)
    return parser


def _add_project_parser(subparsers: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    parser = subparsers.add_parser("project", help="use explicit local project configuration")
    actions = parser.add_subparsers(dest="project_action", required=True)
    add_validation_parsers(actions)
    audit = actions.add_parser("audit-kedro", help="inspect literal Kedro declarations read-only")
    audit.add_argument("project_root", type=Path)
    audit.add_argument(
        "--pipeline", type=Path, required=True, help="pipeline file relative to root"
    )
    audit.add_argument("--catalog", type=Path, default=Path("conf/base/catalog.yml"))
    audit.add_argument("--parameters", type=Path, default=Path("conf/base/parameters.yml"))
    audit.add_argument("--factory", default="create_pipeline")
    audit.add_argument(
        "--architecture-profile", type=Path, help="check the selected Kedro naming conventions"
    )
    for name in ("plan-kedro-prefix", "export-kedro-prefix"):
        prefix = actions.add_parser(name, help="preview or export a literal node-prefix correction")
        prefix.add_argument("project_root", type=Path)
        prefix.add_argument("--pipeline", type=Path, required=True, help="relative pipeline file")
        prefix.add_argument("--architecture-profile", type=Path, required=True)
        prefix.add_argument("--factory", default="create_pipeline")
        if name == "export-kedro-prefix":
            prefix.add_argument("--output", type=Path, required=True, help="new review directory")
            prefix.add_argument("--approved-sha256", required=True, help="reviewed plan hash")
    for name in ("inspect", "plan", "generate"):
        action = actions.add_parser(name)
        action.add_argument("configuration", type=Path, help="local project JSON settings")
        action.add_argument(
            "--measurement-dir", type=Path, help="new exclusive measurement attempt directory"
        )
        action.add_argument("--case-id", help="case identifier shared by measured attempts")
        if name == "generate":
            action.add_argument("destination", type=Path, help="new directory inside project_root")
    summary = actions.add_parser(
        "measurement-summary", help="summarize local timing attempts and declared effort"
    )
    summary.add_argument("directory", type=Path, help="ledger containing only attempt directories")
    summary.add_argument("--effort", type=Path, help="tool-assisted human effort declaration JSON")
    summary.add_argument(
        "--baseline", type=Path, help="manual/general-assistant baseline declaration JSON"
    )
    comparison = actions.add_parser(
        "prepare-effort-comparison", help="prepare pending human comparison declarations"
    )
    comparison.add_argument("directory", type=Path, help="complete operation measurement ledger")
    comparison.add_argument("output", type=Path, help="new sibling directory for comparison drafts")
    comparison.add_argument(
        "--acceptance-criteria", required=True, help="shared task acceptance text"
    )
    comparison.add_argument("--setup-mode", required=True, choices=("first_use", "reuse"))
    comparison.add_argument(
        "--operator", required=True, help="prospective operator or pending label"
    )


def _project_operation(args: argparse.Namespace) -> int:
    if args.project_action in {"plan-kedro-prefix", "export-kedro-prefix"}:
        return _kedro_prefix_operation(args)
    if args.project_action == "audit-kedro":
        profile = (
            None
            if args.architecture_profile is None
            else load_kedro_profile(args.architecture_profile)
        )
        audit = audit_kedro_project(
            KedroAuditRequest(
                args.project_root, args.pipeline, args.catalog, args.parameters, args.factory
            )
        )
        report = audit.to_dict()
        if profile is not None:
            report["profile_check"] = check_kedro_audit_profile(audit, profile).to_dict()
        sys.stdout.write(json.dumps(report, sort_keys=True, indent=2) + "\n")
        return 0
    if args.project_action in {"validation-plan", "validate"}:
        return validation_cli(args)
    if args.project_action == "prepare-effort-comparison":
        paths = prepare_effort_comparison(
            args.directory,
            args.output,
            acceptance_criteria=args.acceptance_criteria,
            setup_mode=args.setup_mode,
            operator=args.operator,
        )
        sys.stdout.write(
            json.dumps(
                {"status": "collection_pending", "files": [str(path) for path in paths]},
                sort_keys=True,
                indent=2,
            )
            + "\n"
        )
        return 0
    if args.project_action == "measurement-summary":
        summary = summarize_conversion_measurements(
            args.directory,
            effort=None if args.effort is None else load_effort_declaration(args.effort),
            baseline=None if args.baseline is None else load_effort_declaration(args.baseline),
        )
        sys.stdout.write(json.dumps(summary, sort_keys=True, indent=2, allow_nan=False) + "\n")
        return 0
    if (args.measurement_dir is None) != (args.case_id is None):
        raise LocalOperationError(
            "LM001", "--measurement-dir and --case-id must be supplied together"
        )
    configuration = load_local_project_configuration(args.configuration)
    request: InspectRequest | PlanRequest | GenerateRequest
    if args.project_action == "inspect":
        request = InspectRequest(configuration)
    elif args.project_action == "plan":
        request = PlanRequest(configuration)
    else:
        request = GenerateRequest(configuration, args.destination)
    result = (
        run_local_operation(request)
        if args.measurement_dir is None
        else measure_local_operation(request, args.measurement_dir, case_id=args.case_id)
    )
    payload = result.to_dict()
    sys.stdout.write(json.dumps(payload, sort_keys=True, indent=2) + "\n")
    return ERROR_EXIT_CODE if payload["status"] == "blocked" else 0


def _kedro_prefix_operation(args: argparse.Namespace) -> int:
    request = KedroPrefixRequest(
        args.project_root,
        args.pipeline,
        load_kedro_profile(args.architecture_profile),
        args.factory,
    )
    if args.project_action == "plan-kedro-prefix":
        payload = plan_kedro_node_prefix(request).to_dict()
    else:
        paths = export_kedro_node_prefix(request, args.output, approved_sha256=args.approved_sha256)
        payload = {"status": "review_exported", "files": [str(path) for path in paths]}
    sys.stdout.write(json.dumps(payload, sort_keys=True, indent=2) + "\n")
    return 0


def _add_source_parsers(subparsers: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    inspect_parser = subparsers.add_parser(
        "inspect-blocks", help="inspect explicit Python functions without execution"
    )
    inspect_parser.add_argument("source", type=Path, help="source .py or .ipynb file")
    inspect_parser.add_argument(
        "--project-root", type=Path, default=None, help="root used to label source paths"
    )
    plan_parser = subparsers.add_parser(
        "plan",
        help="render a Markdown conversion report for a notebook",
    )
    plan_parser.add_argument("notebook", type=Path, help="path to the source notebook")
    plan_parser.add_argument(
        "--project-root",
        type=Path,
        default=None,
        help="root used to normalize notebook-relative paths",
    )
    _add_conversion_arguments(plan_parser)
    generate_parser = subparsers.add_parser(
        "generate",
        help="generate a minimal Kedro project from a notebook",
    )
    generate_parser.add_argument("notebook", type=Path, help="path to the source notebook")
    generate_parser.add_argument("output_dir", type=Path, help="destination directory to create")
    generate_parser.add_argument(
        "--project-root",
        type=Path,
        default=None,
        help="root used to normalize notebook-relative paths",
    )
    generate_parser.add_argument(
        "--package-name",
        default="generated_notebook",
        help="Python package name for the generated Kedro project",
    )
    _add_conversion_arguments(generate_parser)
    generate_parser.add_argument(
        "--regression-contract",
        type=Path,
        help="explicit notebook regression expectations and CSV fixtures",
    )
    generate_parser.add_argument(
        "--model-output",
        help="explicit source leaf symbol to save as a local versioned pickle model",
    )
    generate_parser.add_argument(
        "--node-types",
        type=Path,
        help="source-bound explicit notebook dataset type declarations (JSON)",
    )
    generate_parser.add_argument(
        "--enforce-node-types",
        action="store_true",
        help="emit runtime class/frame metadata checks for explicit --node-types declarations",
    )


def _add_workflow_parsers(subparsers: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    preparation = subparsers.add_parser(
        "prepare-workflow", help="preview declared orchestration or publish a new review copy"
    )
    preparation.add_argument(
        "source", type=Path, help="existing Python module inside a regular package"
    )
    preparation.add_argument(
        "definition", type=Path, help="explicit orchestration declaration JSON"
    )
    preparation.add_argument("--project-root", type=Path, default=None)
    preparation.add_argument(
        "--output-dir", type=Path, help="publish a new review copy; otherwise preview only"
    )
    provenance = subparsers.add_parser(
        "capture-workflow-provenance",
        help="bind explicit source Git, generated files and installed versions",
    )
    provenance.add_argument(
        "source", type=Path, help="original Python module in the selected package"
    )
    provenance.add_argument(
        "configuration",
        type=Path,
        help="workflow JSON selecting the original application and inputs",
    )
    provenance.add_argument(
        "generated_project", type=Path, help="published application-aware Kedro project"
    )
    provenance.add_argument("output_dir", type=Path, help="new directory for the provenance report")
    provenance.add_argument("--project-root", type=Path, required=True)
    provenance.add_argument("--python", type=Path, required=True, dest="python_executable")
    for command in ("plan-workflow", "generate-workflow"):
        parser = subparsers.add_parser(
            command, help="plan or generate an explicit linear functional workflow"
        )
        parser.add_argument("source", type=Path, help="source .py or .ipynb")
        parser.add_argument("configuration", type=Path, help="explicit workflow JSON configuration")
        parser.add_argument("--project-root", type=Path, default=None)
        if command == "generate-workflow":
            parser.add_argument("output_dir", type=Path)
            parser.add_argument("--package-name", default="generated_workflow")
            parser.add_argument("--architecture-profile", type=Path)
            parser.add_argument(
                "--regression-contract",
                type=Path,
                help="explicit JSON expectations; never inferred by executing source",
            )


def _capture_workflow_provenance(args: argparse.Namespace) -> int:
    paths = capture_workflow_provenance(
        args.source,
        load_functional_workflow_configuration(args.configuration),
        args.generated_project,
        args.output_dir,
        project_root=args.project_root,
        python_executable=args.python_executable,
    )
    sys.stdout.write(
        json.dumps({"status": "captured", "files": [str(path) for path in paths]}, indent=2) + "\n"
    )
    return 0


def _prepare_workflow(args: argparse.Namespace) -> int:
    definition = load_workflow_preparation_definition(args.definition)
    if args.output_dir is None:
        files, copies = render_workflow_preparation(
            args.source, definition, project_root=args.project_root
        )
        manifest = json.loads(files[Path("workflow-preparation.json")])
        payload = {
            "publication_status": "not_written",
            "manifest": manifest,
            "adapter_source": files[Path(manifest["proposal"]["adapter"])],
            "copy_targets": [target.as_posix() for _, target in copies],
        }
    else:
        paths = prepare_functional_workflow(
            args.source, definition, args.output_dir, project_root=args.project_root
        )
        payload = {
            "publication_status": "review_copy_written",
            "status": "unreviewed_proposal",
            "execution_status": "not_run",
            "files": [str(path) for path in paths],
        }
    sys.stdout.write(json.dumps(payload, sort_keys=True, indent=2) + "\n")
    return 0


def _functional_workflow(args: argparse.Namespace) -> int:
    if args.command == "inspect-blocks":
        analysis = analyze_functional_blocks_path(args.source, project_root=args.project_root)
        sys.stdout.write(analysis.to_json())
        return 0 if analysis.complete else ERROR_EXIT_CODE
    configuration = load_functional_workflow_configuration(args.configuration)
    if args.command == "plan-workflow":
        plan = plan_functional_workflow_path(
            args.source, configuration, project_root=args.project_root
        )
        sys.stdout.write(plan.to_json())
    else:
        profile = (
            None
            if args.architecture_profile is None
            else load_kedro_profile(args.architecture_profile)
        )
        files = generate_functional_kedro_project(
            args.source,
            configuration,
            args.output_dir,
            project_root=args.project_root,
            package_name=args.package_name,
            architecture_profile=profile,
            regression_contract=None
            if args.regression_contract is None
            else load_workflow_regression_contract(args.regression_contract),
        )
        sys.stdout.write(
            f"Created functional Kedro project at {args.output_dir} ({len(files)} files)\n"
        )
    return 0


def _add_behavioral_parsers(
    subparsers: argparse._SubParsersAction[argparse.ArgumentParser],
) -> None:
    behavioral_parser = subparsers.add_parser(
        "behavioral-benchmark",
        help="run, capture, recover, replay or compare behavioral benchmark evidence",
    )
    behavioral_actions = behavioral_parser.add_subparsers(dest="behavioral_action", required=True)
    behavioral_run = behavioral_actions.add_parser(
        "run", help="run a local Ollama model and write a reproducible artifact"
    )
    _add_behavioral_corpus_arguments(behavioral_run)
    behavioral_run.add_argument("output", type=Path, help="new artifact path to create")
    behavioral_run.add_argument(
        "--ollama-model", required=True, metavar="MODEL", help="downloaded local Ollama model"
    )
    behavioral_run.add_argument(
        "--ollama-base-url",
        default=DEFAULT_OLLAMA_BASE_URL,
        metavar="URL",
        help="local Ollama server URL",
    )
    behavioral_run.add_argument(
        "--ollama-timeout",
        type=float,
        default=DEFAULT_OLLAMA_TIMEOUT_SECONDS,
        metavar="SECONDS",
        help="Ollama request timeout in seconds",
    )
    behavioral_run.add_argument(
        "--include-parameter-evidence",
        action="store_true",
        help="include deterministic parameter evidence in node-code prompts",
    )
    _add_behavioral_execution_arguments(behavioral_run)
    behavioral_run.add_argument(
        "--capture-dir",
        type=Path,
        default=None,
        help="new directory for durable raw outcomes before validation/execution",
    )
    capture_info = behavioral_actions.add_parser(
        "capture-info", help="inspect response capture completeness without execution"
    )
    capture_info.add_argument("capture", type=Path, help="response capture directory")
    capture_recover = behavioral_actions.add_parser(
        "recover", help="evaluate a complete response capture without contacting Ollama"
    )
    capture_recover.add_argument("capture", type=Path, help="response capture directory")
    _add_behavioral_corpus_arguments(capture_recover)
    capture_recover.add_argument("output", type=Path, help="new recovered artifact path")
    capture_recover.add_argument(
        "--allow-untrusted-code-execution",
        action="store_true",
        help="authorize validated captured proposals in local subprocesses",
    )
    behavioral_replay = behavioral_actions.add_parser(
        "replay", help="revalidate and re-execute recorded responses without Ollama"
    )
    behavioral_replay.add_argument("artifact", type=Path, help="source artifact to replay")
    _add_behavioral_corpus_arguments(behavioral_replay)
    behavioral_replay.add_argument("output", type=Path, help="new replay artifact path to create")
    _add_behavioral_execution_arguments(behavioral_replay)
    behavioral_compare = behavioral_actions.add_parser(
        "compare", help="compare acceptance, behavior and latency across two artifacts"
    )
    behavioral_compare.add_argument("baseline", type=Path, help="baseline artifact")
    behavioral_compare.add_argument("candidate", type=Path, help="candidate artifact")
    behavioral_compare.add_argument(
        "--output", type=Path, default=None, help="new comparison JSON path to create"
    )
    for action in (behavioral_run, behavioral_replay):
        action.add_argument(
            "--proposal-format",
            choices=("full-code", "node-body", "bound-full-code"),
            default="full-code",
            help="explicit response/artifact format (default: full-code)",
        )
    behavioral_compare.add_argument(
        "--proposal-format",
        choices=("full-code", "node-body"),
        default="full-code",
        help="explicit response/artifact format (default: full-code)",
    )
    format_compare = behavioral_actions.add_parser(
        "compare-formats", help="compare corpus-bound full code with body-only evidence"
    )
    format_compare.add_argument("full_code", type=Path, help="corpus-bound full-code artifact")
    format_compare.add_argument("node_body", type=Path, help="body-only candidate artifact")
    format_compare.add_argument(
        "--output", type=Path, default=None, help="new comparison JSON path"
    )


def _add_conversion_arguments(parser: argparse.ArgumentParser) -> None:
    _add_planner_arguments(parser)
    parser.add_argument(
        "--architecture-profile", type=Path, help="versioned JSON Kedro architecture profile"
    )


def _add_behavioral_corpus_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("behavioral_corpus", type=Path, help="reviewed behavioral case directory")
    parser.add_argument("node_code_corpus", type=Path, help="reviewed node-code case directory")
    parser.add_argument(
        "--project-root",
        type=Path,
        default=Path(),
        help="root used to resolve reviewed notebook paths",
    )


def _add_behavioral_execution_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--allow-untrusted-code-execution",
        action="store_true",
        help="explicitly authorize validated proposal execution in local subprocesses",
    )
    parser.add_argument(
        "--execution-timeout",
        type=float,
        default=10.0,
        metavar="SECONDS",
        help="timeout for each isolated behavioral scenario",
    )


def _add_planner_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--planner",
        type=PlannerMode,
        choices=tuple(PlannerMode),
        default=PlannerMode.DETERMINISTIC,
        help="planning mode (default: deterministic)",
    )
    _add_ollama_arguments(parser)


def _add_ollama_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--ollama-model",
        default=None,
        metavar="MODEL",
        help="downloaded local Ollama model required by the hybrid planner",
    )
    parser.add_argument(
        "--ollama-base-url",
        default=DEFAULT_OLLAMA_BASE_URL,
        metavar="URL",
        help="local Ollama server URL",
    )
    parser.add_argument(
        "--ollama-timeout",
        type=float,
        default=DEFAULT_OLLAMA_TIMEOUT_SECONDS,
        metavar="SECONDS",
        help="Ollama request timeout in seconds",
    )


def _plan_from_args(args: argparse.Namespace) -> ConversionPlan:
    return plan_notebook_path(
        args.notebook,
        project_root=args.project_root,
        planner=args.planner,
        ollama_model=args.ollama_model,
        ollama_base_url=args.ollama_base_url,
        ollama_timeout_seconds=args.ollama_timeout,
    )


def _plan(args: argparse.Namespace) -> int:
    profile = (
        None if args.architecture_profile is None else load_kedro_profile(args.architecture_profile)
    )
    plan = _plan_from_args(args)
    sys.stdout.write(render_conversion_report(plan, architecture_profile=profile))
    return 0


def _generate(args: argparse.Namespace) -> int:
    profile = (
        None if args.architecture_profile is None else load_kedro_profile(args.architecture_profile)
    )
    plan = _plan_from_args(args)
    validate_conversion_plan(plan)
    created_files = generate_kedro_project(
        plan,
        args.output_dir,
        package_name=args.package_name,
        architecture_profile=profile,
        source_facts=None
        if args.regression_contract is None
        and args.model_output is None
        and args.node_types is None
        else analyze_notebook_path(args.notebook, project_root=args.project_root),
        regression_contract=None
        if args.regression_contract is None
        else load_notebook_regression_contract(args.regression_contract),
        model_output=args.model_output,
        enforce_node_types=args.enforce_node_types,
        node_types=None
        if args.node_types is None
        else load_notebook_type_contract(args.node_types),
    )
    sys.stdout.write(f"Created Kedro project at `{args.output_dir}`\n")
    for path in created_files:
        sys.stdout.write(f"- `{path}`\n")
    return 0


def _benchmark(args: argparse.Namespace) -> int:
    modes = tuple(dict.fromkeys(args.planners))
    includes_hybrid = PlannerMode.HYBRID in modes
    planners = {}
    for mode in modes:
        uses_ollama_settings = mode is PlannerMode.HYBRID or not includes_hybrid
        planner_name = (
            mode.value if mode is PlannerMode.DETERMINISTIC else f"hybrid:{args.ollama_model}"
        )
        planners[planner_name] = create_semantic_planner(
            mode,
            ollama_model=args.ollama_model if uses_ollama_settings else None,
            ollama_base_url=(
                args.ollama_base_url if uses_ollama_settings else DEFAULT_OLLAMA_BASE_URL
            ),
            ollama_timeout_seconds=(
                args.ollama_timeout if uses_ollama_settings else DEFAULT_OLLAMA_TIMEOUT_SECONDS
            ),
        )
    try:
        cases = load_planning_corpus(args.corpus)
    except ValueError as error:
        raise PlanningBenchmarkError(str(error)) from error
    report = run_planning_benchmark(cases, planners, project_root=args.project_root)
    sys.stdout.write(planning_benchmark_to_json(report))
    return 0


def _behavioral_benchmark(args: argparse.Namespace) -> int:
    try:
        if args.behavioral_action == "capture-info":
            sys.stdout.write(
                json.dumps(response_capture_summary(load_response_capture(args.capture)), indent=2)
                + "\n"
            )
            return 0
        if args.behavioral_action == "recover":
            return _recover_response_capture(args)
        if args.behavioral_action == "run":
            return _run_behavioral_benchmark(args)
        if args.behavioral_action == "replay":
            return _replay_behavioral_benchmark(args)
        if args.behavioral_action == "compare":
            return _compare_behavioral_benchmarks(args)
        if args.behavioral_action == "compare-formats":
            comparison = compare_generation_formats(
                load_corpus_bound_code_artifact(args.full_code),
                load_node_body_benchmark_artifact(args.node_body),
            )
            return _write_comparison(args.output, comparison)
    except ValueError as error:
        if isinstance(error, BehavioralBenchmarkArtifactError):
            raise
        raise BehavioralBenchmarkArtifactError(str(error)) from error
    raise BehavioralBenchmarkArtifactError(
        f"unsupported behavioral benchmark action: {args.behavioral_action!r}"
    )


def _run_behavioral_benchmark(args: argparse.Namespace) -> int:
    if args.proposal_format == "node-body":
        return _run_node_body_benchmark(args)
    behaviors = load_behavioral_corpus(args.behavioral_corpus)
    nodes = load_node_code_corpus(args.node_code_corpus)
    execution = BehavioralExecutionConfig(timeout_seconds=args.execution_timeout)
    provider = OllamaNodeCodeProvider(
        args.ollama_model,
        base_url=args.ollama_base_url,
        timeout_seconds=args.ollama_timeout,
        include_parameter_evidence=args.include_parameter_evidence,
    )
    captured_provider, early_provenance = _with_response_capture(
        args, behaviors, nodes, provider, execution
    )
    runner = (
        run_corpus_bound_code_benchmark
        if args.proposal_format == "bound-full-code"
        else run_behavioral_code_benchmark
    )
    report = runner(
        behaviors,
        nodes,
        captured_provider,
        allow_untrusted_code_execution=args.allow_untrusted_code_execution,
        project_root=args.project_root,
        prompt_version=provider.prompt_version,
        execution_config=execution,
    )
    configuration = BehavioralBenchmarkConfiguration(
        ollama_base_url=args.ollama_base_url,
        provider_timeout_seconds=args.ollama_timeout,
        include_parameter_evidence=args.include_parameter_evidence,
        execution=execution,
    )
    provenance = early_provenance or collect_environment_provenance(
        project_root=args.project_root,
        ollama_base_url=args.ollama_base_url,
        model_name=args.ollama_model,
    )
    if isinstance(report, CorpusBoundCodeBenchmarkReport):
        bound_artifact = create_corpus_bound_code_artifact(report, provenance, configuration)
        write_corpus_bound_code_artifact(args.output, bound_artifact)
        digest = corpus_bound_code_artifact_sha256(bound_artifact)
    else:
        artifact = create_behavioral_benchmark_artifact(report, provenance, configuration)
        write_behavioral_benchmark_artifact(args.output, artifact)
        digest = behavioral_benchmark_artifact_sha256(artifact)
    sys.stdout.write(f"Created behavioral benchmark artifact `{args.output}` ({digest})\n")
    return 0


def _replay_behavioral_benchmark(args: argparse.Namespace) -> int:
    if args.proposal_format == "node-body":
        return _replay_node_body_benchmark(args)
    source = (
        load_corpus_bound_code_artifact(args.artifact)
        if args.proposal_format == "bound-full-code"
        else load_behavioral_benchmark_artifact(args.artifact)
    )
    original = source.benchmark if isinstance(source, CorpusBoundCodeBenchmarkArtifact) else source
    behaviors = load_behavioral_corpus(args.behavioral_corpus)
    nodes = load_node_code_corpus(args.node_code_corpus)
    execution = BehavioralExecutionConfig(
        timeout_seconds=args.execution_timeout,
        max_request_bytes=original.configuration.execution.max_request_bytes,
        max_result_bytes=original.configuration.execution.max_result_bytes,
        max_capture_bytes=original.configuration.execution.max_capture_bytes,
    )
    configuration = BehavioralBenchmarkConfiguration(
        ollama_base_url=original.configuration.ollama_base_url,
        provider_timeout_seconds=original.configuration.provider_timeout_seconds,
        include_parameter_evidence=original.configuration.include_parameter_evidence,
        execution=execution,
    )
    if isinstance(source, CorpusBoundCodeBenchmarkArtifact):
        bound_report = replay_corpus_bound_code_benchmark(
            source,
            behaviors,
            nodes,
            allow_untrusted_code_execution=args.allow_untrusted_code_execution,
            project_root=args.project_root,
            execution_config=execution,
        )
        bound_artifact = create_corpus_bound_code_artifact(
            bound_report,
            collect_environment_provenance(project_root=args.project_root),
            configuration,
            mode="replay",
            source_artifact_sha256=corpus_bound_code_artifact_sha256(source),
        )
        write_corpus_bound_code_artifact(args.output, bound_artifact)
        digest = corpus_bound_code_artifact_sha256(bound_artifact)
    else:
        report = replay_behavioral_benchmark(
            source,
            behaviors,
            nodes,
            allow_untrusted_code_execution=args.allow_untrusted_code_execution,
            project_root=args.project_root,
            execution_config=execution,
        )
        artifact = create_behavioral_benchmark_artifact(
            report,
            collect_environment_provenance(project_root=args.project_root),
            configuration,
            mode="replay",
            source_artifact_sha256=behavioral_benchmark_artifact_sha256(source),
        )
        write_behavioral_benchmark_artifact(args.output, artifact)
        digest = behavioral_benchmark_artifact_sha256(artifact)
    sys.stdout.write(f"Created behavioral benchmark replay `{args.output}` ({digest})\n")
    return 0


def _compare_behavioral_benchmarks(args: argparse.Namespace) -> int:
    if args.proposal_format == "node-body":
        comparison = compare_node_body_benchmark_artifacts(
            load_node_body_benchmark_artifact(args.baseline),
            load_node_body_benchmark_artifact(args.candidate),
        )
    else:
        comparison = compare_behavioral_benchmark_artifacts(
            load_behavioral_benchmark_artifact(args.baseline),
            load_behavioral_benchmark_artifact(args.candidate),
        )
    return _write_comparison(args.output, comparison)


def _write_comparison(output: Path | None, comparison: dict[str, object]) -> int:
    if output is not None:
        write_json_exclusive(output, comparison)
        sys.stdout.write(f"Created behavioral benchmark comparison `{output}`\n")
    else:
        sys.stdout.write(
            json.dumps(
                comparison,
                indent=2,
                sort_keys=True,
                ensure_ascii=True,
                allow_nan=False,
            )
            + "\n"
        )
    return 0


def _run_node_body_benchmark(args: argparse.Namespace) -> int:
    behaviors = load_behavioral_corpus(args.behavioral_corpus)
    nodes = load_node_code_corpus(args.node_code_corpus)
    execution = BehavioralExecutionConfig(timeout_seconds=args.execution_timeout)
    provider = OllamaNodeBodyProvider(
        args.ollama_model,
        base_url=args.ollama_base_url,
        timeout_seconds=args.ollama_timeout,
    )
    captured_provider, early_provenance = _with_response_capture(
        args, behaviors, nodes, provider, execution
    )
    report = run_node_body_benchmark(
        behaviors,
        nodes,
        captured_provider,
        allow_untrusted_code_execution=args.allow_untrusted_code_execution,
        project_root=args.project_root,
        execution_config=execution,
    )
    configuration = BehavioralBenchmarkConfiguration(
        ollama_base_url=args.ollama_base_url,
        provider_timeout_seconds=args.ollama_timeout,
        include_parameter_evidence=True,
        execution=execution,
    )
    artifact = create_node_body_benchmark_artifact(
        report,
        early_provenance
        or collect_environment_provenance(
            project_root=args.project_root,
            ollama_base_url=args.ollama_base_url,
            model_name=args.ollama_model,
        ),
        configuration,
    )
    write_node_body_benchmark_artifact(args.output, artifact)
    sys.stdout.write(
        f"Created node-body benchmark artifact `{args.output}` "
        f"({node_body_benchmark_artifact_sha256(artifact)})\n"
    )
    return 0


def _with_response_capture(
    args: argparse.Namespace,
    behaviors: Sequence[BehavioralCase],
    nodes: Sequence[NodeCodeCase],
    provider: OllamaNodeCodeProvider | OllamaNodeBodyProvider,
    execution: BehavioralExecutionConfig,
) -> tuple[
    OllamaNodeCodeProvider | OllamaNodeBodyProvider | ResponseCaptureProvider,
    BehavioralBenchmarkProvenance | None,
]:
    if args.capture_dir is None:
        return provider, None
    provenance = collect_environment_provenance(
        project_root=args.project_root,
        ollama_base_url=args.ollama_base_url,
        model_name=args.ollama_model,
    )
    configuration = BehavioralBenchmarkConfiguration(
        args.ollama_base_url,
        args.ollama_timeout,
        args.proposal_format == "node-body" or args.include_parameter_evidence,
        execution,
    )
    captured = create_response_capture(
        args.capture_dir,
        behaviors,
        nodes,
        provider,
        provenance=provenance,
        configuration=configuration,
        prompt_version=provider.prompt_version,
        proposal_format=args.proposal_format,
        allow_untrusted_code_execution=args.allow_untrusted_code_execution,
        project_root=args.project_root,
    )
    return captured, provenance


def _recover_response_capture(args: argparse.Namespace) -> int:
    capture = load_response_capture(args.capture)
    report = recover_response_capture(
        capture,
        load_behavioral_corpus(args.behavioral_corpus),
        load_node_code_corpus(args.node_code_corpus),
        allow_untrusted_code_execution=args.allow_untrusted_code_execution,
        project_root=args.project_root,
    )
    provenance = collect_environment_provenance(project_root=args.project_root)
    configuration = capture.configuration
    if isinstance(report, CorpusBoundCodeBenchmarkReport):
        bound = create_corpus_bound_code_artifact(
            report,
            provenance,
            configuration,
            mode="replay",
            source_artifact_sha256=capture.capture_sha256,
        )
        write_corpus_bound_code_artifact(args.output, bound)
    elif isinstance(report, NodeBodyBenchmarkReport):
        body = create_node_body_benchmark_artifact(
            report,
            provenance,
            configuration,
            mode="replay",
            source_artifact_sha256=capture.capture_sha256,
        )
        write_node_body_benchmark_artifact(args.output, body)
    else:
        full = create_behavioral_benchmark_artifact(
            report,
            provenance,
            configuration,
            mode="replay",
            source_artifact_sha256=capture.capture_sha256,
        )
        write_behavioral_benchmark_artifact(args.output, full)
    sys.stdout.write(
        f"Created recovered benchmark artifact `{args.output}` "
        f"from capture {capture.capture_sha256}\n"
    )
    return 0


def _replay_node_body_benchmark(args: argparse.Namespace) -> int:
    source = load_node_body_benchmark_artifact(args.artifact)
    behaviors = load_behavioral_corpus(args.behavioral_corpus)
    nodes = load_node_code_corpus(args.node_code_corpus)
    original = source.benchmark.configuration
    execution = BehavioralExecutionConfig(
        timeout_seconds=args.execution_timeout,
        max_request_bytes=original.execution.max_request_bytes,
        max_result_bytes=original.execution.max_result_bytes,
        max_capture_bytes=original.execution.max_capture_bytes,
    )
    configuration = BehavioralBenchmarkConfiguration(
        ollama_base_url=original.ollama_base_url,
        provider_timeout_seconds=original.provider_timeout_seconds,
        include_parameter_evidence=True,
        execution=execution,
    )
    report = replay_node_body_benchmark(
        source,
        behaviors,
        nodes,
        allow_untrusted_code_execution=args.allow_untrusted_code_execution,
        project_root=args.project_root,
        execution_config=execution,
    )
    artifact = create_node_body_benchmark_artifact(
        report,
        collect_environment_provenance(project_root=args.project_root),
        configuration,
        mode="replay",
        source_artifact_sha256=node_body_benchmark_artifact_sha256(source),
    )
    write_node_body_benchmark_artifact(args.output, artifact)
    sys.stdout.write(
        f"Created node-body benchmark replay `{args.output}` "
        f"({node_body_benchmark_artifact_sha256(artifact)})\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
