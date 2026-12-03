# Documentation

[Repository README](../README.md)

The root README is the short introduction, installation and quick start. This index is the
entry point for detailed documentation. Documents are grouped by purpose, not creation date.

## Reading paths

- **Use the tool:** start with the repository quick start, then compatibility, hybrid planning
  and the local Ollama guide if needed.
- **Understand or extend the core:** read architecture, the MVP contract, notebook facts,
  semantic planning and the node-code/body contracts.
- **Evaluate proposals:** read the behavioral comparison contract, select a corpus, then use
  the benchmark and capture/replay guides. Consult measured experiments separately.
- **Plan the product:** read the detailed project status, conversion roadmap and product vision.

## Status conventions

**Reference/guide** documents describe boundaries or workflows; their stated scope and
limitations still apply. **Snapshot** and **measured** documents record evidence for particular
corpora and runtimes, not general accuracy. **Roadmap**, **proposal** and **original design**
documents contain future work. **Rejected experiment** documents preserve unsuccessful evidence.
The compatibility policy is authoritative for supported runtimes and library-support levels.

## Product

| Document | Status | Purpose |
| --- | --- | --- |
| [Project overview](product/overview.md) | Original design | Context, intended interfaces, scope and principles extracted from the old README. |
| [Detailed project status](product/project-status.md) | Reviewed: 2026-11-25 | Compiler alignment audit, capability readiness, implemented APIs and historical evidence. |
| [Conversion roadmap](product/roadmap.md) | Compiler priorities; V1/V2 history retained | Incremental dependencies/acceptance, next read-only Kedro audit and existing milestones. |
| [Product vision](product/product-vision.md) | ML Engineering Compiler direction; broader features proposed | Analyze/diagnose, transform, standardize and verify; optional semantic assistance, distribution, evaluation and separate optimization. |

## Guides

| Document | Purpose |
| --- | --- |
| [Kedro architecture profiles](guides/kedro-profiles.md) | Versioned JSON conventions, default/custom generation, compatibility and source mappings. |
| [VS Code extension](guides/vscode-extension.md) | Build/install the desktop prototype, inspect/preview/generate, review type/schema gaps and import separate financial journey evidence. |
| [Real workflow setup](guides/real-workflow-setup.md) | Separate source facts, proposed graph, candidate parameters and typed I/O/runtime gaps; exercise the synthetic slice and prepare a provenance-bound paired validation trial. |
| [Hybrid planning](guides/hybrid-planning.md) | Supported suggestions, assembly and deterministic fallback. |
| [Local Ollama provider](guides/ollama-provider.md) | Provider setup, Python usage and loopback safety boundary. |
| [Body-only Ollama provider](guides/ollama-node-body.md) | Body-generation API, provenance and limitations. |
| [Durable response capture](guides/response-capture.md) | Capture, inspect and recover evidence without new model calls. |
| [Release process](guides/releasing.md) | Prepare verified engine/VSIX pairs, checksums, reviewed tags and draft GitHub Releases. |

## Reference

| Document | Purpose |
| --- | --- |
| [Architecture](reference/architecture.md) | Components, dependency direction, API boundaries and testing strategy. |
| [Compatibility policy](reference/compatibility.md) | Runtime targets, supported patterns and explicit exclusions. |
| [MVP contract](reference/mvp-contract.md) | Initial analysis scope, accepted/rejected constructs and diagnostics. |
| [Notebook facts schema](reference/notebook-facts-schema.md) | Source facts, provenance and interchange representation. |
| [Semantic planning contract](reference/semantic-planning-contract.md) | Requests, suggestions, validation and trust boundaries. |
| [Node code contract](reference/node-code-contract.md) | Full-code proposals, static fidelity checks and provider API. |
| [Node body contract](reference/node-body-contract.md) | Body-only responses and deterministic function assembly. |
| [Exact parameter evidence](reference/node-parameter-evidence.md) | Supported source-expression substitutions and their evidence. |
| [Behavioral comparison contract](reference/behavioral-comparison-contract.md) | Observable values, comparators, execution and consent boundaries. |
| [Source accounting](reference/source-accounting.md) | Statement destinations, AST/catalog/parameter/dependency checks and high-level conversion enforcement. |
| [Functional block inspection](reference/functional-blocks.md) | Analysis-only explicit functions from Python/notebook inputs, source provenance, dependencies and supported-subset diagnostics. |
| [Functional workflow to Kedro](reference/functional-workflows.md) | Explicit linear entrypoints, JSON I/O/scalar parameters, source accounting, generation and paired execution evidence. |
| [Tests delivered with functional projects](reference/generated-workflow-tests.md) | Explicit expectations, standalone pytest tests, gaps/negative controls and opt-in fresh-environment wheel/Kedro bootstrap evidence. |
| [Tests delivered with notebook projects](reference/generated-notebook-tests.md) | Explicit pinned CSV fixtures, typed observations, standalone pytest, missing-oracle reports and isolated procedural wheel/CLI checks. |
| [Notebook model outputs](reference/model-outputs.md) | Explicit single-leaf versioned pickle storage, declaration preview and supplied fresh-process prediction checks. |
| [Explicit notebook dataset types](reference/node-types.md) | Source-bound declarations, optional class/DataFrame metadata checks, schema gaps and separate execution evidence. |
| [Local project operations](reference/local-operations.md) | Explicit root-anchored settings, typed inspect/plan/generate requests/results, real file previews and static-only publication boundaries. |
| [Explicit generated validation](reference/generated-project-validation.md) | Reviewed notebook test snapshots, selected runtime, consent-bound execution, cancellation and separate local evidence. |
| [Read-only Kedro audit](reference/kedro-audit.md) | Selected pipeline declarations, catalog and parameter names, source identities and unresolved scope. |

## Evaluation

The [banking/insurance cases](evaluation/banking-insurance-cases.md) add synthetic procedural
datasets, independent checks, measured limitations and preserved conversion refusals.

The [nested financial models](evaluation/nested-financial-models.md) exercise composed sklearn
estimators on the same records, with fitted-state checks and preserved runtime failures. Their
[measured installation journeys](evaluation/nested-financial-models.md#measured-installation-journeys)
add explicit captured-source probes, fresh installed tests/CLI/reload and separate machine/human timing scopes.

These documents define corpora and protocols. Some also retain earlier observations; consult
the dedicated experiment reports for their frozen settings, decisions and limitations.

| Document | Purpose |
| --- | --- |
| [Planning evaluation corpus](evaluation/planning-evaluation-corpus.md) | Reviewed planning cases, structural metrics and benchmark CLI. |
| [Independent node-code corpus](evaluation/node-code-evaluation-corpus.md) | Hand-authored references, source binding and negative controls. |
| [Fresh node corpus v3](evaluation/fresh-node-corpus-v3.md) | Four additional tasks, twelve scenarios and independent controls. |
| [Synthetic whole-notebook pilot](evaluation/synthetic-notebook-pilot.md) | Simulation plus real CSV catalog loading, full-workflow checks and negative controls; human review pending. |
| [Synthetic pilot review](evaluation/synthetic-pilot-review.md) | Pending human checklist, hand calculations and explicit approval evidence. |
| [Whole-notebook experiment](evaluation/whole-notebook-experiment.md) | Full experiment proposal: review gates, frozen controls and opt-in nine-node LLM measurement; no live runner. |
| [Offline notebook body batch](evaluation/offline-notebook-body-batch.md) | Implemented recorded-response static preflight/assembly and trusted pilot execution; no live runner. |
| [Draft notebook source binding](evaluation/notebook-source-binding.md) | Read-only file hashes, deterministic reconstruction and drift rejection; human review stays pending. |
| [Draft notebook body capture](evaluation/notebook-body-capture.md) | Exclusive request/raw-outcome inventory and offline static replay; no model calls or worker. |
| [Draft notebook pipeline worker](evaluation/notebook-pipeline-worker.md) | Consent-gated complete DAG execution, typed observations and offline behavioral replay/comparison; review pending. |
| [Draft notebook pipeline artifacts](evaluation/notebook-pipeline-artifacts.md) | Exclusive execution/comparison reports, runtime identities, offline inspection and compatible consent-gated replay; review pending. |
| [Notebook human review evidence](evaluation/notebook-human-review.md) | Pending requests, externally declared review proofs and explicit operator-accepted contract wrappers; no automatic fixture approval. |
| [Draft notebook execution ledger](evaluation/notebook-execution-ledger.md) | Pre-worker reservations, exclusive linked outcomes and all-attempt offline accounting, including unfinished attempts; no live campaign runner. |
| [Draft notebook Ollama controls](evaluation/notebook-ollama-controls.md) | Opt-in metadata-only samples, raw evidence, requested/advertised/unknown effective settings and offline identity compatibility; no inference. |
| [Offline notebook campaign preflight](evaluation/notebook-campaign-preflight.md) | Reviewed evidence, exact proposed chat requests/budgets and exclusive all-slot capture accounting; no dispatcher or inference. |
| [Node code benchmark](evaluation/node-code-benchmark.md) | Static acceptance, AST fidelity and historical prompt/validator experiments. |
| [Behavioral code benchmark](evaluation/behavioral-code-benchmark.md) | Consent-gated execution, observable comparisons and archived runs. |
| [Body-only benchmark and replay](evaluation/node-body-benchmark.md) | Body artifacts, replay and compatible comparisons. |
| [Generation format comparison](evaluation/generation-format-comparison.md) | Corpus-bound full-code versus body-only comparison controls. |

## Experiments

| Document | Status | Purpose |
| --- | --- | --- |
| [Prepared coding-agent comparison](experiments/prepared-agent-comparison.md) | Measured: 2026-11-17 | Supported and boundary-focused batches: matched runtime/identity/error acceptance, blocked oversized/control-flow/fan-out inputs and separate timing boundaries. |
| [Local code-model comparison](experiments/local-code-model-comparison.md) | Measured | Controlled full-code comparison on the eight-task development corpus. |
| [Statement-retention prompt](experiments/node-code-statement-retention.md) | Rejected experiment | Preserved evidence for the regressive v5 candidate. |
| [Body-only model measurements](experiments/node-body-local-measurements.md) | Measured | Repeated body runs and replays on the development corpus. |
| [Fresh v3 format measurements](experiments/fresh-v3-format-measurements.md) | Measured | Same-runtime repeated comparisons on four fresh tasks. |

## Decisions and history

- [ADR 0027 - Generated model reload checks](decisions/0027-generated-model-reload-checks.md):
  supplied prediction probes and standalone tests for the actual persisted version.

- [ADR 0025: explicit procedural regression contracts](decisions/0025-procedural-regression-contract.md):
  independent supplied oracles, typed observations and unchanged default/functional generation.

- [ADR 0001: use uv](decisions/0001-use-uv.md): accepted dependency-management decision.
- [ADR 0002: incremental platform evolution](decisions/0002-incremental-platform-evolution.md):
  shared-core direction, two entrypoints and the bounded generation-reliability milestone.
- [ADR 0003: minimal Kedro profiles](decisions/0003-minimal-kedro-profiles.md): deterministic
  naming/organization, opt-in adoption and preservation of computational contracts.
- [ADR 0004: shared engine and local interface](decisions/0004-shared-engine-and-local-interface.md):
  reusable operation core, future local app/VS Code surfaces and the first source-accounting slice.
- [Agent instructions](../AGENTS.md): development conventions, verification and project memory.
- [Changelog](../CHANGELOG.md): release-facing changes.
- [Development journal](../JOURNAL.md): chronological work, decisions and unresolved questions.
- [ADR 0005: explicit functional block inspection](decisions/0005-explicit-functional-block-inspection.md):
  analysis first, honest Python/notebook origins and a later generation/behavior increment.
- [ADR 0006: linear functional workflow generation](decisions/0006-linear-functional-workflow-generation.md):
  explicit wiring, preserved call order/object identity and reuse of the Kedro renderer/writer.
- [ADR 0007: explicit generated regression tests](decisions/0007-explicit-generated-regression-tests.md):
  supplied oracles, standalone tests, explicit gaps and separate execution evidence.
- [ADR 0008: local operation contracts](decisions/0008-local-operation-contracts.md): existing
  deterministic engines, explicit local settings, shared rendering and preview/publication boundaries.
- [ADR 0009: VS Code operation interface](decisions/0009-vscode-operation-interface.md): native
  Explorer/editor controls, the local Python bridge and explicit destination confirmation.
- [ADR 0010: source-ordered functional joins](decisions/0010-source-ordered-functional-joins.md):
  opt-in ordered calls, explicit ordering-only inputs, unchanged business interfaces and bounded evidence.
- [ADR 0011: explicit source package context](decisions/0011-explicit-source-package-context.md):
  bounded raw source/resource preservation, original imports, inventory binding and dependency limits.
- [ADR 0012: explicit orchestration preparation](decisions/0012-explicit-orchestration-preparation.md):
  declared calls, separate synthesized adapter facts and a new review copy before persistent I/O.
- [ADR 0013: explicit file-reference inputs](decisions/0013-explicit-file-reference-inputs.md):
  raw file/sidecar inventories, staged path arguments and preserved application domain readers.
- [ADR 0014: memory-only functional results](decisions/0014-memory-only-functional-results.md):
  explicit nonpersistent final objects, assign-mode identity and separate expectation/artifact gaps.
- [ADR 0018 - Explicit workflow provenance](decisions/0018-explicit-workflow-provenance.md)
  records original Git context, published byte inventories and selected-interpreter metadata.
- [ADR 0019 - Opt-in conversion measurements](decisions/0019-opt-in-conversion-measurements.md)
  separates operation durations, retained attempts and declared human/baseline comparisons.
- [ADR 0020 - Bounded regression fixtures](decisions/0020-bounded-regression-fixtures.md)
  keeps metadata bounded while snapshotting pinned JSON scenarios for standalone delivered tests.
- [ADR 0021 - Preserved helper control flow](decisions/0021-preserved-helper-control-flow.md)
- [ADR 0022 - Explicit regression exception outcomes](decisions/0022-explicit-regression-exceptions.md)
- [ADR 0023 - Explicit source-ordered shared data](decisions/0023-explicit-ordered-shared-data.md)
- [ADR 0024 - Procedural mixed-cell ownership](decisions/0024-procedural-mixed-cell-ownership.md)
  extends function bodies with conservative local bindings while keeping orchestration explicit.
- [ADR 0025 - Fitted Pipeline alias guard](decisions/0025-fitted-pipeline-alias-guard.md)
  rejects bounded dependencies on shared fitted state without changing source or memory policies.
- [ADR 0026 - Explicit notebook model output](decisions/0026-explicit-notebook-model-output.md)
  binds one declared leaf to local versioned storage without changing business code or inferring types.
- [ADR 0028 - Explicit notebook types](decisions/0028-explicit-notebook-types.md):
  operator declarations, source/dataset binding and separate runtime validation.
- [ADR 0029 - Runtime notebook type checks](decisions/0029-runtime-notebook-type-checks.md):
  explicit opt-in class boundaries, source-preserving decorators and prepared-versus-executed status.
- [ADR 0030 - Bounded DataFrame schemas](decisions/0030-bounded-dataframe-schemas.md):
  explicit ordered columns/dtypes, readonly runtime checks and preserved source/evidence boundaries.
- [ADR 0031 - Explicit generated validation](decisions/0031-explicit-generated-validation.md):
  reviewed private notebook test snapshots, bounded execution and separate evidence.
- [ADR 0032 - Read-only Kedro audit](decisions/0032-read-only-kedro-audit.md) records the
  literal reconstruction boundary and optional data-only YAML reader.
- [ADR 0033 - Kedro prefix review](decisions/0033-kedro-prefix-review.md) records literal
  prefix previews, review identity and disjoint bundle export.
- [ADR 0017 - Application-aware workflow preparation](decisions/0017-application-aware-workflow-preparation.md)
  records original project layout, metadata capture and subsequent explicit conversion.
- [ADR 0016 - Explicit application distributions](decisions/0016-explicit-application-distributions.md)
  records static metadata capture, separate installation, original layout and runtime evidence.
- [ADR 0015: declared runtime artifact destinations](decisions/0015-declared-runtime-artifact-destinations.md):
  exact parameter bindings, consuming-call checks and preserved application-owned writes.

## Maintaining documentation

- Keep the root README short and usable without reading internal contracts.
- Choose a folder by purpose and add every new document to this index.
- Link detailed documents back to this index and distinguish implemented scope from proposals.
- Keep measurements bound to their original corpus/runtime; do not rewrite them as new accuracy.
- Update inbound and outbound links when moving a document, including fragments.
- Keep historical evidence and roadmap completion states intact during navigation changes.
- Maintain vision, architecture, status and roadmap in their existing documents; record
  significant approved decisions in ADRs rather than duplicating journal history.
- Run the offline navigation checks with `uv run pytest -o addopts= tests/unit/test_documentation.py`.

The 2026-10-11 reorganization changes document paths on the current branch. Earlier commits
and release tags retain their old paths. Use this index for current navigation; external
bookmarks to the old flat `docs/` layout need updating after merge.
