# Development Journal

## 2026-12-05 - Resolve procedural loop dependencies

Tracked iteration-local reads and conditional writes in top-level procedural loops. Replayed
static analysis on the same scikit-learn insurance notebook. Its seven unresolved-name findings
cleared, with the original 88 statements preserved. Six unhandled expressions and the
mixed-cell source restriction still block its full conversion.

## 2026-12-05 - External insurance notebook trial

Tried the published 0.3.0 wheel on the original scikit-learn 1.9.1 Tweedie insurance
notebook. A line-leading percent operator inside a valid multiline expression triggered
the magic diagnostic. The analyzer now parses valid Python first, preserving the existing
blocking handling for actual directives. The same notebook passes source inspection after
the fix. Planning remains blocked by six unaccounted standalone expressions, seven unresolved
names and the mixed-cell input boundary. The original bytes were preserved throughout the
static trial. [Upstream example](https://scikit-learn.org/1.9/auto_examples/linear_model/plot_tweedie_regression_insurance_claims.html)

## 2026-12-05 - Prepare GitHub Pages and POC feedback

Added an Actions workflow to publish the static download page from `main` with an optional
Plausible script. The GitHub issue form records progress and friction through voluntary answers.
The VS Code client offers its fixed public URL once per profile after generation or a blocked
inspection. The code, configuration and source artifacts stay local during conversion.

## 2026-12-05 - Public prerelease and POC download page

Published the 0.3.0 engine and 0.4.1 VSIX through the tagged GitHub Release after checking the
six workflow-built files, five checksums and commit-bound manifest. The download page now pins
this release and is accessible to anyone with its link. An anonymous browser loaded the page,
and anonymous downloads of the wheel, VSIX and checksum file matched the reviewed bytes.

## 2026-12-04 - Engine 0.3.0 and VS Code 0.4.1 release preparation

Prepared the next downloadable pair from the merged Kedro audit and Windows onboarding work.
The engine minor version includes the selected-pipeline audit, profile findings and reviewable
prefix corrections. The extension patch adds interpreter recovery guidance. Updated the lock
metadata without changing dependencies and moved the implemented changes into dated notes.
The published downloads and static page promotion remain separate from this candidate.

## 2026-12-04 - Download page for the VS Code preview

Added a static page for the published 0.2.0 engine and 0.4.0 VSIX, with direct release links,
checksums, version requirements, a worked example and the Windows walkthrough. The example
shows the three-node pipeline and CSV catalog observed in the installed-wheel onboarding check.
Browser checks exercised the page at 1440, 390 and 320 pixels. The release guide now records
how to review the pinned pair and demo links together when the public release changes.

## 2026-12-04 - First-conversion onboarding on Windows

Verified the published 0.2.0 wheel and 0.4.0 VSIX against their released hashes, installed
them in fresh local environments, and used the installed wheel to inspect, preview and
generate the bundled procedural regression example. A control notebook with a Jupyter magic
was blocked. The separate runtime installed from the local uv cache. The first pytest run
hit Windows temporary-folder permissions. A new workspace-local basetemp recovered all five
supplied tests, and `kedro run` completed all three nodes. The guide includes the first
conversion and this recovery step.

Distinguished an unavailable Python executable and an environment missing the engine from
other operation failures. Installed the candidate VSIX and exercised its commands in the
Windows VS Code test host with and without a workspace. Both runs tested recovery from a
missing executable and a fresh engine-free virtual environment, while retaining blocked
source diagnostics. These checks cover one Windows machine and Python 3.12. The walkthrough's
pip commands are the end-user equivalent of the cached uv installs used for this check.

## 2026-12-03 - Reviewable Kedro node-prefix correction

Added a source- and profile-bound preview for one selected pipeline factory. The plan inserts
prefixes inside simple literal names and checks the reconstructed declarations. The export
revalidates the hash and uses the existing writer for a new disjoint review bundle. Byte fidelity,
conflict/staleness refusals, idempotence and a paired synthetic Kedro run have targeted tests.

## 2026-12-03 - Profile findings for existing Kedro pipelines

Reused the versioned Kedro profile and selected-pipeline audit snapshot to check explicit node
prefixes and names of standard pipeline directories. The report binds versioned findings to the
pipeline and profile identities and preserves unknowns for dynamic or implicit names. The API
consumes captured facts and the CLI adds an optional section when a profile is selected.

## 2026-12-03 - Read-only Kedro pipeline audit

Added API and CLI inspection of one explicit existing Kedro factory and two selected YAML
files. The result records literal call bindings, observed edges, config-name lookups, byte
identities and unresolved scope. Optional data-only PyYAML parsing preserves the base dependency
surface. Verification covers a project generated from the synthetic credit case and negative
syntax, config, path and ambiguity cases. Organizational policy and patching remain separate.

## 2026-11-25 - ML Engineering Compiler documentation alignment

Audited the main 7fbc0ff baseline against implementation contracts, tests, ADRs and historical
experiments. Recorded implemented/partial/experimental/planned capabilities in the existing status
document and mapped notebook facts/plans, functional contracts, operation snapshots and the Kedro
writer to the compiler direction. Kept the naming-profile boundary, unknowns, explicit runtime
consent, provider limits and pending independent pilot review unchanged.

Extended the vision to analyze/diagnose, transform, standardize and verify, with optional LLM
assistance and separate objective-driven optimization. Prioritized read-only existing Kedro audit
before policy correction or common-IR generalization, with onboarding/distribution preparation
alongside it and explicit authorization for public publication. Updated existing architecture,
roadmap, README/index and agent guidance; no new feature, API, dependency, framework or release.
The separate model-specific preprocessing branch is not part of this audit baseline or change.

## 2026-11-24 - Paired 0.2.0 engine / 0.4.0 extension release preparation

Prepared the engine version/uv lock and dated 0.2.0 changelog while retaining the 0.1.0 history.
The existing extension stays at 0.4.0. A repository-owned bundle tool verifies source/compiled
artifact bytes and paired metadata before using the shared writer to stage the wheel, sdist,
VSIX, concise notes, manifest and checksums. Version/tag/stale-content refusals precede writes;
post-copy checks prevent accepting a changed bundle. The tool performs no external publication.

CI now reviews the six-file bundle and tests the actual wheel in a separate core-only environment.
The tag workflow checks main ancestry, Python/frontend/host checks and the complete pair before
creating a draft; 0.x drafts are marked prerelease. Public publication, PyPI/Marketplace upload,
new runtime coverage and pilot/scientific approval remain separate. No tag or Release is created
by this preparation PR.

## 2026-11-24 - Explicit generated notebook test validation

Added a shared read-only review and explicitly approved runtime boundary for generated notebooks
with supplied regression tests. The operation reuses current renderer identities, captures a
private copy and selected interpreter, supervises fixed pytest execution with bounded logs and
records separate terminal outcomes/postflight identities. CLI and VS Code 0.4.0 compose the same
contract, including graceful stdin cancellation, read-only review/logs and reset of stale UI runs.
No dependency installation, source/oracle rewrite or static-report promotion occurs.

The tiny synthetic persisted-model example exercises actual saved-model/fresh-process reload
and client cancellation. Early Windows attempts reached their budget under nested pytest capture;
direct bounded output capture completes the original tests without altering their expectations.
Those failed attempts remain local evidence. Unit checks cover stale consent, drift, copy races,
missing environment, skipped/failed tests, malformed reports, bounded reads and cleanup failures.
The first runtime contract is notebook-only and is not a sandbox or pilot/scientific approval.
See [ADR 0031](docs/decisions/0031-explicit-generated-validation.md).

## 2026-11-23 - VS Code type and schema summaries

Extension 0.3.2 now reads the existing node-types report from previews or bounded published
files and presents declared classes, ordered frame metadata, extra-column policies, untyped
datasets and declared DataFrames without schemas. Prepared runtime task lists remain separate
from not_run validation; missing/unsupported reports cannot imply complete coverage or passing
execution. Report errors preserve other summaries and completed publication. Presentation and
real host checks exercise annotation/class/schema modes and published report read failures.
No engine transformation, schema authoring, ML execution or evidence/consent contract changes.

## 2026-11-23 - Bounded DataFrame metadata schemas

Extended the independent notebook type contract to 1.1 with immutable ordered column/dtype
declarations and explicit extra-column policies for declared DataFrame datasets. Shared
generation binds the same dataset versions/profiles, validates finite metadata/budgets without
pandas imports, and composes readonly runtime metadata checks with the unchanged class validator.
Input/output ValueError diagnostics remain active under -O; no data conversion, reorder, fill,
row-value inspection or source instruction rewrite is introduced. Reports keep prepared policy
and schema gaps separate from execution evidence. Valid 1.0 paths retain their output.

Testing exposed intended error-order differences: header-only CSVs have object dtypes and fail
strict metadata before original asserts. Separate opt-in regression expectations record that
failure while original notebooks, fixtures, expectations and observations stay intact. Raw
target labels can be missing before maturity filtering, so the credit metadata schema covers
dates/followup and scored numeric outputs, leaving target handling to original business rules.
Positive pipelines/reloads, optimized failure controls and wheel-only runtime checks exercise
the new path. [ADR 0030](docs/decisions/0030-bounded-dataframe-schemas.md) records its scope.

## 2026-11-23 - Optional runtime notebook dataset class enforcement

Added an explicit enforce_node_types switch around the existing source-bound declarations.
Shared generation validates flags/contracts before publication and emits a standalone stdlib
helper plus decorators only for declared boundaries. Runtime TypeError diagnostics distinguish
input mismatches (before source) and output class/tuple mismatches (before return to Kedro).
Exact builtin scalar and isinstance object checks preserve return identity, source signatures,
documentation and exceptions. Source body ASTs/asserts and default/annotation-only output stay
unchanged; class checks are not schema/value/fitted-state checks, coercion or a sandbox.

The credit builder adds a separate checked settings asset without modifying source/data/oracles
or historical records. Unit controls exercise refusal timing, scalar/object policies, partial
outputs, source-error identity and static planning. The small nested-model delivered tests run
under both profiles with checks on/off; optimized Kedro failures leave no model output. An
isolated optimized interpreter imports the generated wheel and enforces classes without a
converter import. Generation-time reports retain not_run; actual evidence remains separate.
[ADR 0029](docs/decisions/0029-runtime-notebook-type-checks.md) records the boundary.

## 2026-11-22 - Explicit notebook dataset type declarations

Added an optional independently versioned declaration pinned to notebook bytes and actual
generated dataset identities. Finite scalar/pandas/NumPy/sklearn types propagate to producer
return slots and consuming arguments, preserving versioned redefinitions and naming profiles.
The shared renderer/API/generate CLI/local settings compose the same implementation; VS Code
previews use the existing bridge. Declaration loading is bounded, duplicate-strict and avoids
expression evaluation. Original source facts are required before publication.

Generated runtime imports avoid source/profile identifiers; no ML import or new analysis
dependency is introduced. The report keeps untyped gaps, runtime validation not_run and schema
validation unsupported. Inaccurate declarations never coerce/repair source or become evidence.
The credit builder adds two reproducible opt-in settings/declaration assets while preserving
original notebooks/data/oracles/observations. Targeted controls cover type resolution, source
edits, dataset redefinitions, profiles, safe refusal and declaration/report separation. The
small nested-model delivered pipeline/reload suite also runs with explicit types under both
profiles. [ADR 0028](docs/decisions/0028-explicit-notebook-types.md) records the boundary.

## 2026-11-22 - Documented generated node interfaces

The interactive review identified undocumented/unannotated node wrappers and numerous source
assertions. Added Google-style source/provenance/argument/output documentation, conditional
AssertionError documentation, assertion counts and the optimization-mode limitation to the
shared project renderer. Quoted annotations mark unknown runtime types as Any; scalar parameter
defaults provide provisional hints only. Null/container defaults remain unknown. Private stdlib
imports avoid generated source/profile names; no ML import, type discovery or dependency is added.

The deterministic body/return and strict provider contracts remain unchanged. Tests compare
instruction ASTs and original assertion failures, check optimized behavior and annotation
resolution, and exercise profiles, collisions, future imports and literal-safe provenance.
Precise reviewed DataFrame/model types and explicit domain-validation refactoring remain open.

## 2026-11-22 - Visible command feedback in VS Code

The interactive user trial reported apparently inactive configuration/inspection commands.
Its extension output recorded successful inspection and previews, but the commands did not
reveal a hidden panel or open their result. Added explicit selection feedback, view focus and
automatic summaries after inspection/preview/confirmed generation. Display errors are caught
separately from completed operations so publication success is retained.

Actual host tests now exercise command activation, a closed sidebar, real view visibility and
the active summary editor, including the folderless demo case. The runner can target an extracted
VSIX through NTK_TEST_EXTENSION_PATH; CI adds a folderless host run. The extension version is
0.3.1. Engine transformation rules, execution boundaries and source projects remain unchanged.

## 2026-11-22 - VS Code conversion and validation summaries

Added a native Explorer/read-only Markdown summary over existing engine envelopes and published
regression/model declarations, with session process timings including Python startup/I/O.
Success, blockers, failures and cancellations retain their scope. Settings selection clears
session state; ordinary source edits require another inspection/preview. The engine and its
operation/consent contracts remain unchanged.

Explicit financial journey evidence imports accept bounded UTF-8 case/profile reports and
display source/snapshot identities, declared outcomes and nested machine durations separately.
Import does not verify current configuration, authenticate execution, approve science or
measure human savings. Fixed-case format and status/exit-code/count checks retain partial
failures and reject inconsistent success claims. Invalid imports preserve previous snapshots;
post-publication report read errors preserve completed generation.

Protocol/presentation and actual VS Code host checks cover read-only summaries, negative
declarations, failed import/process lifecycle and generation/report boundaries. The extension
version is 0.3.0; no provider, ML analysis dependency or transformation-rule change is introduced.

## 2026-11-22 - Measured installed financial-model journeys

Added a fixed-case developer harness composing the existing local operations, measurement kit,
model leaf and generated reload contract. Original nested credit/lapse sources, data, settings,
expectations and observation snapshots remain unchanged. An explicit reference subprocess
captures eight predetermined validation probes; this source-derived oracle is labelled separately
from independent scientific expectations. No analysis dependency or transformation rule changes.

Each profile variant uses a fresh wheel installation with seven known runtime versions matching
the reference, an installed-package/no-converter probe and an empty source directory. Twelve
delivered tests, ordinary CLI model saving, exact-version reload, wrong-oracle comparison failures
and protected byte identities establish bounded runtime evidence. A separate CI job exercises
the four journeys without changing the original six-variant bootstrap. Logs, partial batch states,
runtime identities and machine timing scopes are retained; human effort and savings remain null.

The first attempt retained a preparation failure caused by an invalid effort setup-mode label;
it was corrected to reuse and subsequent attempts use new destinations. The selected Windows
results are recorded separately from the original model observations. Generated guidance exposes
the prepared settings to the VS Code interface but does not claim a timed UI/user trial.

## 2026-11-21 - Delivered persisted-model prediction checks

Extended the notebook regression contract with optional schema 1.1 model_checks. Explicit
positive scenarios, bounded array/frame/pinned-CSV probes, predict/predict_proba methods and
numeric oracles bind to the declared model leaf. Generation validates and compiles text without
model execution or new analysis dependencies. Default/schema 1.0 output remains unchanged.

Delivered tests run training in isolated temporary versioned storage, check the original
scenario expectations and load the exact saved artifact in a fresh Python process. They
compare shape, dtype, finite values and explicit tolerances, with artifact hashes before/after.
A new four-row authored example supplies labels/probabilities without deriving an oracle by
execution. Selected-runtime integration checks include plain/nested models, both profiles,
CSV/inline-frame probes and deliberately wrong models, corrupt pickles, false oracles and
changed storage declarations. Original financial data/source/oracle/observation snapshots
remain unchanged. Full fitted-state, scientific quality and fresh-install coverage of these
new cases remain separate. See [ADR 0027](docs/decisions/0027-generated-model-reload-checks.md).

## 2026-11-21 - Explicit persisted notebook model leaf

Added one opt-in model_output identifier through notebook generation API, CLI and local settings.
Original source facts and accounting remain mandatory. Binding uses the latest actual generated
leaf, including rebound names/profiles, and rejects intermediate, ordering-consumed or reserved
parameter datasets. Fixed local versioned PickleDataset storage uses the stdlib backend already
available in the generated project dependencies; analysis imports no model/serializer library.

Generation emits only catalog/declaration/guide text. Supplied tests verify the model catalog
entry exactly but retain isolated memory outputs and unchanged missing-model oracles. Both
nested financial models pass fitted-state/prediction reload under both profiles/runners, CLI
version preservation, fresh-process reload and fresh-catalog collision checks. Their source,
data, original settings, expectations and observation snapshots remain unchanged; optional
project-model.json settings are reproducible. Matching-environment checks do not establish
portable export, arbitrary serialization, scientific quality or fresh-install coverage of
these larger models. See [ADR 0026](docs/decisions/0026-explicit-notebook-model-output.md).

## 2026-11-21 - Bounded fitted Pipeline alias guard

Added SA009 to the recomputed source audit after the nested credit case exposed a source-success/
Kedro-failure alias boundary. A pure AST scan tracks direct imported Pipeline/make_pipeline
constructors, literal named steps, direct bindings and fit calls against proposed task owners.
It rejects external prototype reuse without changing source ASTs, memory policies or dependencies.
Model-owned access and local construction/fitting/export remain eligible; separately constructed
and fitted pipelines need separate copy-boundary reasoning. Annotation-only statements and
immutable disabled/passthrough steps do not invent new object identities.

The original boundary source and measured failure snapshot remain unchanged. Updated acceptance
requires refusal before any destination is published through high-level planning, direct
generation with source facts, CLI and local operations. Working nested-estimator cases retain
their runtime evidence. Dynamic factories/containers, nested wrappers, control flow and general
alias fidelity remain outside this conservative guard. See
[ADR 0025](docs/decisions/0025-fitted-pipeline-alias-guard.md).

## 2026-11-20 — Nested financial estimators

Added two authored nine-cell notebooks on byte-identical baseline financial records: a credit
preprocessing/logistic Pipeline and a lapse CalibratedClassifierCV wrapping preprocessing and
a soft vote. Internal models remain inside training nodes; no graph inference or engine change.
Eight source/Kedro pairs match all leaf outputs under both profiles/runners. Eighteen integration
checks cover fitted preprocessing on each training subset, calendar separation, nested probability
averages, independent metrics/thresholds, ten shipped tests, CLI and deliberate component changes.

Preserved two statically complete runtime boundaries: a fitted external alias succeeds in source
but fails after default Kedro memory copies; temporal stacking fails in both source and Kedro
with sklearn's partition error. Neither is silently repaired. The fitted model remains memory-only
and lacks a generated oracle. Lapse recall remains zero and cost exceeds the no-alert baseline;
calibration machinery does not establish scientific quality. See the
[measured report](docs/evaluation/nested-financial-models.md). Fresh installation of these cases,
general alias handling, persistence and prospective human effort remain separate work.

## 2026-11-20 — Synthetic banking and insurance cases

Added two reproducible, entirely invented portfolios: 4,200 credit snapshots and 5,040 policy
snapshots, with 12 predictors each, missingness, imbalanced events and temporal/channel shifts.
Each ten-cell notebook fits preprocessing on training only, selects its threshold on validation
and scores the held-out 2024 cohort. Embargo years separate 12-month outcome windows. Metadata
and source define targets, feature roles, dates and illustrative costs; no real data is used.

Both cases generate ten nodes and two recognized parameters through the existing engine.
They ship ten explicit regressions, including a hand-calculated metric oracle and source error
cases; absent model-score/node oracles remain gaps. Eight original/Kedro executions matched all
leaf outputs under both profiles/runners. Sixteen integration checks passed, including shipped
tests, CLI, independent metrics/thresholds, holdout perturbations and score inversions.

The frozen selected-runtime snapshot retains weak credit AUC and an all-alert policy, plus a
lapse result worse than the no-alert cost baseline. This verifies conversion, not predictive or
economic usefulness. The initial assertion-only layout and raw-catalog reuse are retained as
SA002/SA008 boundary notebooks; no source-accounting rule was weakened. Fresh installation of
these larger cases, broader notebooks, calibration and human effort remain separate work.
See the [case report](docs/evaluation/banking-insurance-cases.md).

## 2026-11-20 — Isolated procedural project bootstrap

Extended the opt-in trusted-example bootstrap from four functional variants to six, adding
the procedural decision-tree notebook under default/custom naming profiles. Wheel building,
fresh venv installation and source-free execution share one helper. Each variant must execute
five shipped tests and the ordinary Kedro CLI without the converter in its runtime environment.

A separate checker-owned SequentialRunner selected by the CLI observes memory-only procedural
predictions and error against fixed independent expectations. Another isolated invocation adds
one to predictions through an in-memory node wrapper; only the expected post-run observation
mismatch and exit code satisfy that negative control. Source/configuration/input hashes and
original missing-oracle snapshots remain protected; the observer is not generated application
code or an artifact persistence contract. The existing three-version CI matrix uploads both
observation reports. Twenty offline checks cover the harness guards without installation/network.

The first Windows Python 3.12.14 fresh-resolution attempt passed all four functional variants,
then failed one of five procedural-default tests because application control refused the
scikit-learn 1.9.1 `_radius_neighbors` DLL. The custom procedural variant was not run. Logs,
versions and failed evidence remain preserved. No system policy or generated dependency range
was changed. A separate new-environment run with NumPy 2.5.2, SciPy 1.18.0 and scikit-learn 1.9.0
constraints from the existing development lock passed all six variants, with Kedro 1.8.0,
pandas 2.3.3 and pytest 9.2.0. Both procedural CLI observations matched and both deliberate
mutations were rejected. This is selected-version evidence, not a successful unconstrained
Windows resolution or a general notebook/dependency claim. No real project/provider was run.

## 2026-11-19 — Explicit procedural project regressions

Added a separate immutable notebook regression contract with bounded SHA-pinned UTF-8 CSV
captures and supplied JSON, numeric, NumPy-array and flat pandas observations. The shared
backend binds source task IDs and leaf datasets through its actual naming/profile rules;
original source accounting stays mandatory. API, CLI and local operations use the same path.
Default notebook generation and functional regression contracts remain unchanged.

The new three-cell decision-tree notebook has hand-specified training targets and zero
in-sample absolute error. Its five shipped tests cover positive/error pipeline cases and
three node cases. Business mutation, fixture tampering and catalog/setup failures have negative
controls. Reports keep execution not_run and review not_authenticated, with explicit missing
positive model and evaluation-node expectations. No real project, provider or pilot was run.

Model/artifact oracles, richer pandas types and procedural fresh-environment bootstrap remain
separate increments. See [ADR 0025](docs/decisions/0025-procedural-regression-contract.md).

This file provides a chronological record of **Notebook to Kedro** development.

It keeps track of:

- work that has actually been completed;
- architectural decisions and their rationale;
- limitations discovered along the way;
- unresolved questions;
- the next concrete step.

This journal is neither a release changelog nor a simple backlog. An entry is added when work is completed or a structural decision is made.

## Entry convention

New entries should follow this structure whenever possible:

```markdown
## YYYY-MM-DD — Short title

### Completed

- ...

### Decisions

- ...

### Open questions

- ...

### Next step

- ...
```

The newest entries are added at the top, immediately below this convention, so the current state remains easy to find.

---

## 2026-11-19 - Convert bounded procedural mixed cells without source functions

### Completed

- After PR 109 merged, extended the original notebook path to separate leading shared imports
  and one exact CSV boundary from mixed-cell business blocks. Derived views retain original
  facts/IDs/spans; statements are claimed exactly once and task AST checks remain unchanged.
- Force the first CSV read even when its body ignores/overwrites it. Independent SA008 guards
  require imports before loading, a leading preamble, original task order and a business data
  chain; reject raw catalog reloads, retained dynamic/nested CSV readers and omitted read inputs.
  Exact source reader options/alias checks remain enforced. Unmixed plans stay compatible.
- Added a public no-function ML notebook and local settings: four nodes, five parameters and
  CSV copying through the common writer. Reference/pipeline checks compare predictions/accuracy
  under both source layouts, default/custom profiles and SequentialRunner/ThreadRunner. Actual
  catalog reads occur once; stored outputs/execution counts do not supply an oracle. Original
  preparation assertions stop the pipeline. Kedro CLI passes and a business mutation disagrees
  with the unchanged reference without modifying the canonical generated source.
- Existing API/CLI/local operations compose the change. No new dependency, provider call,
  real-project execution, inferred productivity gain or pending pilot approval is introduced.
- Verification: 1,034 compatibility checks, 169 focused static/runtime/documentation checks,
  and the full offline suite (3,231 passed). The secondary CI selection passes 2,905 tests
  with 326 deselected. Both suites reach 100% line/branch coverage (10,233 statements,
  3,076 branches); Ruff check/format and strict mypy on 227 files pass. The synthetic CSV has
  an exact .gitignore exception for source packaging; other files under that data folder stay
  excluded. Final package and CI outcomes are recorded with the PR.

### Decisions

- [ADR 0024](docs/decisions/0024-procedural-mixed-cell-ownership.md) records the narrow ownership
  extension. Facts/planning/audit/local envelopes retain their schemas. Low-level views remain
  proposals; the independent high-level source audit controls eligibility before generation.

### Next step

- Expand procedural layouts and explicit delivered-test contracts with independent cases;
  exploratory cells, arbitrary scopes/aliases and richer I/O remain reported gaps.

## 2026-11-19 - Declare shared intermediate references without changing source semantics

### Completed

- After PR 108 merged, added optional shared_data policy 1.0 to source-ordered schemas 1.2-1.7.
  Only declared nonfinal intermediate outputs consumed at least twice may be reused. Unknown,
  unused, final, boundary and parameter declarations fail; undeclared values stay single-use.
- Reuse existing assign-mode intermediates and adjacent source ordering, preserving original
  ASTs, signatures, object identities, effects and exception propagation without retries.
  Plan/manifest schema 1.7 records exact producer/consumer arguments and single-process scope.
  API/CLI/local previews compose the concrete policy; preparation remains single-use.
- Added paired examples, immutable/binding/publication guards, package composition and actual
  SequentialRunner/ThreadRunner identity/order/failure checks. Negative controls change storage
  to deepcopy or remove the required order edge. Duplicate arguments can share a declared value.
- A new frozen-case follow-up preserves all original inputs and minimum_tests=4. Supplementary
  settings add the explicit buffer policy and one constructor oracle to three unchanged pipeline
  oracles. Independent AST/identity/order/CLI/threaded acceptance passes four shipped tests;
  original arithmetic mutation gives three failures, one pass, zero errors. Generation operations
  took 0.091 s after preparation/imports; acceptance took 5.599 s. Preparation/human effort is not
  measured and no productivity gain is inferred. Original blocked outcomes remain unchanged.
- Verification: 266 focused checks; complete offline suite 3,198 passed; exact secondary CI
  selection 2,886 passed (312 deselected), both at 100% line/branch coverage (10,185 statements,
  3,054 branches). Ruff check/format, strict mypy on 224 files and offline wheel/sdist checks pass.
  All 113 engine modules match packaged bytes and nbformat remains the only runtime requirement.
  Interface envelopes are unchanged; local host UI tests were not rerun.
- CI portability follow-up: the local-operation fixture originally used the repository as
  project_root and pytest's temporary destination, which Linux correctly rejected as outside
  that root. Local verification used a repository-contained basetemp and missed this layout
  difference. Copy the example into a private temporary workspace and keep publication within
  its declared root. Verify all 36 shared-data unit cases with both local and external temporary
  roots; engine containment, workflow behavior and coverage requirements remain unchanged.
- Stabilize the arithmetic negative control against Python's timestamp/size bytecode cache.
  A deterministic reproduction with changed arithmetic but identical size/mtime reused old
  bytecode (four passes); changing size while retaining that timestamp executed the mutation
  (three failures, one pass). Append a harmless test-only comment and deliberately restore
  the old timestamp, then verify all four source/profile variants. No engine/source contract,
  oracle, test-count criterion or coverage threshold changes.

### Decisions

- [ADR 0023](docs/decisions/0023-explicit-ordered-shared-data.md) keeps the closed policy independently
  versioned, preserving existing workflow versions/default output. Runtime evidence remains
  distinct from not_run metadata. No new dependency, financial execution or pilot approval.

### Next step

- Extend prospective matched preparation/correction/review and fresh source cases. Process
  runners, unrestricted sharing and aliased/typed node oracles require separate contracts.

## 2026-11-18 - Deliver explicit source exception regression tests

### Completed

- After PR 107 merged, added regression schema 1.2 with explicit inline or pinned-fixture storage
  and exactly one JSON expected value or raises declaration per pipeline/node case. Preserve
  existing 1.0/1.1 formats, immutable snapshots, byte/hash/path bounds and shared publication.
- Restrict exceptions to seven concrete built-ins and literal messages within 4 KiB UTF-8.
  Pipeline cases name a known unprefixed step. Standalone tests track its exception object,
  require exact concrete type/message and no final JSON output in fresh temporary workspaces;
  catalog setup/registry imports cannot count as expected business failures.
- Add a separate clipping-example contract with the unchanged positive cases plus its two frozen
  ValueError scenarios. A new local run keeps original corpus/input bytes and minimum_tests=14.
  Unchanged independent acceptance passes all 14 shipped tests, AST/runtime/error/CLI/threaded
  checks and the original mutation control (six failures, eight passes, zero errors).
- Prepared configuration plus inspect/plan/generate took 0.113 s after imports/preparation;
  independent acceptance took 6.016 s. Neither clock measures human effort or productivity.
  Original blocked/12-test observations remain unchanged. No real-project/provider run occurs.
- Verification: 213 focused contract/runtime/documentation checks; complete offline suite
  3,123 passed with 100% line/branch coverage (10,144 statements, 3,040 branches), Ruff check/format,
  strict mypy on 221 files and offline wheel/sdist builds. All 112 packaged engine modules match
  source bytes; new tests/example/ADR are included and nbformat remains the only runtime dependency.
  Interface contracts are unchanged; host UI tests were not rerun.
- CI follow-up: Python 3.11/3.13 passed all 2,847 selected tests but failed the unchanged
  coverage gate at 99.92%. The schema 1.2 renderer was exercised only by integration tests,
  which those jobs exclude. Add two static generation tests covering inline/pinned-fixture
  publication, delivered exception checks, captured bytes and declaration/gap metadata.
  Reproducing the exact CI marker selection locally on Python 3.12 now passes 2,849 tests
  with 100% line/branch coverage; runtime code, workflow selection and coverage thresholds
  are unchanged. The secondary interpreter results are verified separately in GitHub Actions.

### Decisions

- Record [ADR 0022](docs/decisions/0022-explicit-regression-exceptions.md). No source execution
  discovers test oracles; generated metadata remains not_run/not_authenticated.

### Next step

- Define a bounded shared-data/source-order contract for the remaining shared mutable fan-out
  case, preserving original identity/mutation behavior and independent acceptance criteria.

## 2026-11-18 - Preserve structured control flow inside function bodies

### Completed

- After PR 106 merged, extended pure functional inspection to preserve if/for/while, raise/pass,
  loop break/continue and loop else inside original function ASTs. Keep the single final value
  return, nested unsupported/dynamic/mutation-write/global/cycle guards and strict entrypoint wiring.
- Added conservative definite-local-binding checks: normal branch intersections, no fallthrough
  after raise/return/break/continue, body-local for targets and no promotion of new loop bindings.
  BL104 warns that runtime paths/counts/termination remain unverified. Facts schemas are unchanged.
- Added paired script/notebook examples and controls for conditional/unbound locals, hidden nested
  constructs, explicit orchestration refusal and analysis without source execution. Runtime tests
  compare original functions and actual registered pipelines under both runners/formats/profiles,
  preserving exact errors, call order and intermediate identity, plus while/else behavior.
- A new copy of the unchanged frozen clipping case now inspects/plans/generates. Independent
  source/default/catalog/oracle/thread/CLI checks and 12 shipped tests pass, with both original
  ValueError paths preserved. The unchanged checker still fails the original 14-shipped-test
  requirement. Preserve that gap: JSON value expectations do not generate exception tests.
  Separate shipped-suite arithmetic controls fail all six affected tests without setup errors.
- Record ADR 0021 and extend existing reference/status/roadmap/evaluation documents. Original
  blocked corpus/history, real runtime approvals and the separate whole-notebook pilot stay intact.
- The complete offline suite passed all 3,068 tests on Windows/Python 3.12.14 with 100% coverage
  of 10,099 statements and 3,024 branches. All 319 targeted checks, strict mypy across 218 files,
  Ruff and formatting passed. Offline source/wheel builds match engine source, include the new
  tests/docs/examples and retain nbformat as the sole runtime requirement. The actual local CLI
  example generated successfully. Interface source is unchanged; host tests were not rerun.

### Decisions

- Keep helper body control flow inside functions instead of inferring graph branches or dropping
  local-binding validation. Conservative loop binding may reject valid source; do not claim
  arbitrary Python, termination proof, execution consent or a fully accepted original comparison.
- Treat explicit exception-test expectations and shared mutable fan-out as separate scopes.
  No new analysis dependency, provider, data serializer or interface rule is introduced.

### Next step

- Define supplied failure expectations so error preservation can be delivered as generated tests;
  retain the explicit source-order/identity gate before adding shared-data graph support.

## 2026-11-18 - Deliver bounded fixture-backed regression contracts

### Completed

- Added regression schema 1.1 with a bounded manifest of relative SHA-pinned complete scenario
  JSON files. Preserve inline 1.0 and its output/budget. Fixtures are limited to 1 MiB each,
  8 MiB total and 100 references, with resolved depth/finite/schema/binding checks unchanged.
- Capture immutable UTF-8 text without application imports or execution. Direct API snapshots
  publish through the shared writer; local requests reload and reject current hash drift before
  publication. Generated suites check contained regular files, budgets and hashes before node
  imports. Reports distinguish original references from generated digest paths.
- Added compatible examples with pinned LF fixture bytes, a committed-example parity check,
  snapshot/path/hash/link/reparse/budget/schema/drift controls and standalone runtime negative
  controls. Existing CLI/local settings require no new command or engine dependency.
- Reused the eight-step notebook and exactly equal resolved expectations in a new local run:
  a 464-byte manifest with 287,792 fixture bytes. Generation completed and independent AST/
  catalog/default/order, three-pipeline/24-node oracle, ThreadRunner, Kedro CLI and 27-test
  checks passed. Original arithmetic mutation produced six expected assertion failures.
  Canonical/input inventories stayed unchanged. Original blocked corpus/history remain intact.
- The complete offline suite passed all 2,974 tests on Windows/Python 3.12.14 with 100% coverage
  of 10,061 statements and 3,008 branches. All 183 targeted checks, strict mypy across 215 files,
  Ruff and formatting passed. Source/wheel builds and engine byte parity passed; new tests/docs/
  examples are present and nbformat remains the sole runtime requirement. The actual CLI fixture
  example generated successfully. Interface source is unchanged; host tests were not rerun.
- New configuration loading and three static operations took 0.175 s in-process after imports/
  preparation; independent acceptance took 8.470 s. Human time and savings remain unmeasured.

### Decisions

- Record ADR 0020: bounded declarations and immutable captured scenario values are separate.
  Raw bytes include line endings. No inferred expectations, automatic review, new runtime consent,
  provider, typed/file-reference/artifact oracle or shared mutable-data support was added.
- Scope this increment to the first observed blockage. Helper control flow and fan-out remain
  separate engineering work; neither historical comparison failure was erased.

### Next step

- Extend helper-body coverage in a separate scope, preserving original code, failure behavior,
  explicit orchestration boundaries and the source-fidelity acceptance checks.

## 2026-11-17 - Preserve larger and unsupported comparison outcomes

### Completed

- After PR 104 merged, created a dedicated branch and froze three targeted synthetic cases:
  an eight-step notebook with 142 raw/140 cleaned records, a notebook with loop/conditional helpers
  and stale saved output, and reference-sensitive shared mutable fan-out with ordered mutations.
- All three fresh-context agents passed their first candidate publication/tests/CLI checks with
  one prompt and no coordinator correction. Independent checks passed nine pipeline and 33 JSON
  node expectations, threading, AST/default/catalog/source-order fidelity, two preserved failure
  paths, actual-node shared identity/events and three arithmetic mutations. All 79 tests passed.
- All three engine conversions were blocked with no project published. Retained two successful
  inspections, one blocked inspection, and all six failed planning/generation attempts. The larger
  contract is 358,514 bytes (81,334 losslessly compacted), above the existing 65,536-byte budget.
  Its originally expected support was disproved; the outer preflight assertion failure remains
  retained. No input, oracle, rule or budget was changed or rerun to produce an accepted project.
- Preserved approximate agent production windows of 254.0, 212.9 and 230.9 seconds, with separate
  independent acceptance. Tool refusal intervals are not successful conversion or productivity.
  Exact model/cost and actual human setup/review intervals remain unavailable.
- Extended the existing measured report, product status/roadmap and data-only corpus with a
  separate challenge batch. Original supported-case records stay unchanged. Detailed candidates,
  logs and the local experiment-specific checker remain ignored. No engine/interface API changed.
- All 76 documentation checks, Ruff and format checks passed. All 21 public input files and three
  prompts round-trip to frozen bytes; materialized copies reproduce all expected static blockages
  without execution/publication. The full engine suite/builds/host tests were not rerun because
  this increment changes data/documentation only.

### Decisions

- Preserve counterexamples to the earlier supported-case latency advantage. This targeted batch
  establishes task-specific coverage boundaries, not a representative accuracy rate or gain.
- Bounded fixture-backed regression contracts are the first concrete follow-up candidate; helper
  control flow and shared-data/source-order semantics need separate reviewed engineering scopes.
  The separate whole-notebook pilot and real financial runtime approvals remain untouched.

### Next step

- Choose a bounded fixture-backed test-contract increment from the observed oversized fixture,
  retaining source fidelity, explicit expectations and resource limits before larger comparisons.

## 2026-11-17 - Expand the prepared agent-versus-converter comparison

### Completed

- On a dedicated branch after PR 103 merged, froze three additional synthetic tasks: an unexecuted
  functional NumPy/scikit-learn regression notebook, four-node ordered JSON join/candidate workflow,
  and original local package/dataclass/resource workflow. Sources, configuration and explicit oracles
  were shared by both methods. No financial data or separately gated whole-notebook pilot was used.
- Three fresh-context coding agents ran concurrently with one prompt each and no coordinator
  correction. Only the generic shared publication writer was allowed, never transformation APIs.
  ML/package agents corrected retained string-key publication errors; join needed no implementation
  correction. The converter completed all nine static operations without correction.
- Both methods passed independent AST/catalog/parameter/order/byte checks, nine pipeline and
  21 JSON node expectations each, threaded runs, the standard Kedro CLI, delivered tests and three
  arithmetic mutations. Agent suites passed 44 tests; converter suites passed 30. Canonical/input
  inventories remained unchanged during coordinator acceptance. Typed JSON node oracles remain
  absent for the package dataclass; additional agent tests do not fill that engine capability gap.
- Approximate agent reference-to-recorded-completion windows were 207.4, 234.0 and 193.8 seconds.
  Converter in-process production took 0.435, 0.399 and 0.422 seconds. Common acceptance is separately
  recorded; source/config preparation, human review and costs were not measured. No ratio is inferred.
- Published only synthetic data, portable prompts and aggregate observations under
  examples/agent_comparison, with an indexed measured report. Detailed candidates, logs and the
  experiment-specific coordinator checker remain ignored locally. No engine/interface API changed.
- All 76 documentation checks, Ruff and format checks passed. All 27 published input files and
  three portable prompts round-trip to frozen bytes; materialized cases inspect/plan successfully.
  Core/interface code is unchanged, so the full engine suite and host tests were not rerun.

### Decisions

- These supported prepared tasks confirm lower converter production latency with matching
  acceptance. One attempt each, concurrent agents and different clock boundaries do not establish
  general notebook coverage, controlled model latency or human productivity.
- Retain failures, internal corrections, explicit typed-oracle gaps and unknown model/cost fields.
  This is a corpus/evidence increment, not a framework, remote provider or live campaign runner.

### Next step

- Add larger and unsupported cases and prospectively observe configuration/correction/review time;
  account for blocked attempts before making broader product or commercial claims.

## 2026-11-17 - Run one frozen-prompt coding-agent comparison

### Completed

- At the user's request, gave one fixed prompt and fresh context to a coding agent for a new
  isolated copy of the controlled scalar functional task. No corrective coordinator follow-up,
  converter solution or transformation API was supplied; only the shared file writer was allowed.
- Both agent and converter projects passed independent structural/AST/catalog/parameter checks,
  three pipeline/six node oracles, the Kedro CLI and delivered tests. Both suites rejected two
  arithmetic mutations in private copies. Agent tests passed 11/11; converter tests passed 9/9.
- Observed an approximate 319 s agent dispatch/completion window and 0.356 s converter in-process
  setup/static operations. Successful common acceptance took 8.710 s and 8.488 s respectively.
  Preserve different clock boundaries; no human effort or saving is inferred.
- Retained the agent's metadata/temp-directory/API test-harness failures and internal correction.
  The coordinator's first tool check hit a Windows pytest temporary-directory error (4.556 s);
  corrected the shared checker for both projects without repairing either canonical candidate.
- Rechecked all six shared/original input files and candidate inventories unchanged. The agent
  additionally built its wheel offline; no installation or real financial runtime was performed.
  Detailed prompts, candidates, inventories and failed/successful logs stay ignored locally.
- All 75 documentation checks, Ruff and format checks passed for this documentation-only
  evidence update. Core/interface code is unchanged; the full engine suite was not rerun.

### Decisions

- This is an external coding-agent experiment, not a new product provider transport. Exact model
  identifier, tokens/cost and prospectively observed human intervals were unavailable.
- One tiny prepared functional script in a reused environment is not a notebook or representative
  productivity study. Agent timing includes authorship/corrections/tests/extra build; converter
  timing excludes prior source/config preparation and separately reported runtime acceptance.

### Next step

- Use larger matched notebook tasks and prospectively record preparation, corrections and review,
  retaining failures and comparable accepted outcomes before estimating human or commercial gain.

## 2026-11-17 - Prepare prospective effort comparison kits

### Completed

- Added prepare_effort_comparison through the operation API/CLI. Complete stable generation
  observations can publish consistently bound tool/manual/general-assistant draft declarations,
  a machine summary and collection instructions into a new sibling directory.
- Kept every form estimated/in_progress with empty segments. Validate fields, retain failed
  attempts and recheck inventory before publication. Existing forms are never overwritten.
- Prepared local kits for a committed functional example, a controlled notebook and one real
  private already-prepared workflow. All nine static operations completed; no application function,
  model training, package installation or provider call was performed. Human work remains pending.
- Rechecked the 50 protected generation files from the earlier real runtime trial unchanged.
  Detailed private source/configuration/observation/identity records remain ignored locally.
- The user volunteered for a controlled manual baseline. Prepared a fresh source-only case and
  its two-node/three-pipeline/six-node-test acceptance contract, validated statically. No tool
  solution was published and no human clock or observation was inferred from that reply.
- The frozen offline suite passed all 2,931 tests on Windows/Python 3.12.14 with 100% coverage
  of 9,967 statements and 2,966 branches. The 135 targeted checks, all 75 documentation checks,
  Ruff, strict mypy across 214 files and offline source/wheel builds passed. Built API/CLI bytes
  match source; nbformat remains the only runtime dependency. The unchanged interface was not
  retested locally in this increment.

### Decisions

- These kits aid prospective collection rather than reconstructing human effort. Existing tool
  outputs can bias baselines; use independent operators or fresh counterbalanced matched cases.
- The real task begins at a supplied adapter and explicit configuration. Its prior preparation,
  installation and runtime checks remain outside this particular static-conversion comparison.
  Neither the mixed three-case pilot nor the pending forms establish a productivity gain.
- Extend ADR 0019's observation/declaration contract without a universal project specification,
  new runtime dependency, automatic acceptance or additional execution authorization.

### Next step

- Record actual human intervals and same-criteria acceptance on the scoped matched tasks, keeping
  failures and learning/setup effects visible before estimating product value.

## 2026-11-17 - Measure conversion work separately from pipeline execution

### Completed

- Added an opt-in wrapper for existing inspect/plan/generate requests with unchanged results,
  diagnostics, source accounting and publication guards. Default calls collect nothing.
- Reserved exclusive measurement directories through the shared writer, protected source/package/
  settings/generation targets and retained operation duration/status, source identities, diagnostics
  and unfinished attempts. Added a read-only all-attempt summary and CLI flags/summary command.
- Bound optional human effort declarations to the current inventory. Comparisons require matching
  primary source, acceptance criteria, setup mode and declared acceptance, with explicit
  measured/estimated labels. Human and elapsed differences stay separate; negative savings remain.
- Exercised the actual measurement API on the committed static functional example. All three
  operations completed, with no application execution and no human/baseline declarations. The
  summary correctly reports no established saving. Demo records stay ignored locally.
- Added ADR 0019 and updated product/reference documentation. There is no extra dependency,
  operation envelope/configuration change or interface implementation.
- The final frozen offline suite passed all 2,915 tests on Windows/Python 3.12.14 with 100%
  coverage of 9,939 statements and 2,964 branches. The targeted 119 checks cover the new module
  completely. All 75 documentation checks, Ruff and strict mypy across 214 files passed.
  Offline source/wheel builds include the exact modules/tests and retain nbformat alone at runtime.
- All 24 VS Code protocol checks and the actual VS Code 1.145.3 command host passed. Native
  output capture confirms exit zero; the first PowerShell redirection treated npm stderr progress
  as an error despite successful host assertions. No interface source changes were needed.
- An earlier full pass encountered the new ADR before its index edit completed; the finished
  document index and subsequent complete suite pass. No source/fixture changes occurred during
  the successful final suite.

### Decisions

- Time existing operations only; preparation, installation, runtime validation, collection overhead,
  process startup and human/journey time need separate observations. Source hashing can warm caches.
- Operator declarations do not authenticate review, prove task equivalence, authorize execution
  or approve the notebook pilot. Primary-source binding is partial project/input evidence.

### Open questions

- Actual human baselines and matched accepted tasks are not collected yet. The earlier real
  pipeline comparison is behavioral evidence and receives no retrospective productivity estimate.

### Next step

- Collect first-use/reuse conversion effort on matched tasks with normal manual work, a general
  coding assistant and this tool, counting configuration, corrections, review and failures.

## 2026-11-17 - Execute the explicitly authorized private validation pair

### Completed

- The user explicitly validated the linked local worksheet and authorized its two real private
  invocations. Recorded the actual reply in a new exclusive declaration bound to exact definition,
  provenance and harness digests. Preserved the proposal and pending template as historical records.
- Rechecked frozen identities and destinations, then ran the original installed functions and the
  registered generated pipeline once each, using naive/one_step, seed 42 and validation only.
  Both processes completed with exit code zero within their budgets; no retry was performed.
- The retained report records matched_scoped_expectations: exact decoded prediction/dtype/order
  agreement, finite independently recomputed metrics, typed-result descriptors, protocol/candidate
  metadata, source/lock/version evidence and observed ambient Git context all passed.
- Each path retained its 18 expected artifacts. Original/staged source, input and generated
  protected bytes plus selected-runtime metadata still match after execution. Rechecked all
  retained artifact byte identities and exact decoded table agreement without rerunning the app.
- Kept detailed predictions, metric values, paths, hashes, user declaration and execution evidence
  ignored locally. Updated capability/reference/roadmap claims only to this scoped real result.

### Decisions

- This establishes one frozen-case integration comparison, without predictive-quality thresholds,
  visual figure equivalence or final-test scoring. The independent notebook pilot remains pending.
- Actual operator consent is separate from synthetic declarations and from the original proposal's
  preparation-time pending fields. Human identity is not authenticated by the local declaration.

### Next step

- Identify the smallest shared artifact/comparison contract justified by the real evidence, keeping
  broader engines, candidate evaluation, existing-project edits and optimization separately scoped.

## 2026-11-17 - Check the bounded paired validation harness

### Completed

- Added tools/run_workflow_trial.py as a standalone opt-in developer bridge for the concrete
  loader/benchmark result and artifact contract. Normal conversion, runtime APIs, generated
  regression contracts and the interface remain separate.
- Added original-file import checks, installed metadata/source/generated preflight, exact
  operator-declaration bindings, exclusive attempt/worker claims and retained observations,
  invocations, partial-file inventories and protected postflight checks.
- Implemented exact decoded Parquet, independent finite MAE/RMSE, protocol/candidate metadata,
  result descriptor and source/lock/version comparisons. Ambient Git values are checked against
  actual worker observations; visual figure equivalence remains not_checked.
- Added an independently specified three-observation synthetic application, editable installation,
  full direct/registered execution and negative controls for artifacts, values, types, provenance,
  consent, failures and timeouts. PyArrow and editable build support are locked test dependencies;
  the engine still depends only on nbformat at runtime.
- Preserved the earlier private proposal and prepared a new script-bound worksheet with a pending
  consent template. Its authorized runtime preflight verified 25 application/generated module
  origins, current metadata and frozen source/generated/input identities without invoking the
  selected loaders or benchmark. Actual real-project benchmark execution remains not_run.
- All 2,858 offline tests passed on Windows/Python 3.12.14, preserving the configured 100% engine
  line/branch coverage (9,751 statements, 2,928 branches). The 21 new installed synthetic checks,
  all 74 documentation checks, Ruff, strict mypy across 212 files and offline source/wheel builds
  passed. The source archive includes the exact harness/fixtures and the wheel keeps nbformat
  as its only runtime requirement. The interface was unchanged and was not retested locally.

### Decisions

- Keep this narrow bridge outside the engine until actual reviewed trial evidence establishes
  reusable contracts. No universal executor, implicit serializers or scientific quality oracle.
- Retain every reserved attempt and partial output. The immediate worker has a timeout and
  retained logs are capped; full subprocess capture remains memory-buffered and descendant
  processes are not an operating-system containment guarantee.

### Open questions

- Actual orchestration/scientific review and explicit real benchmark execution consent are pending.
  Synthetic declarations do not approve the real pair or the independent notebook pilot.

### Next step

- Present the checked harness and frozen worksheet for actual review/consent, then execute the
  scoped pair and retain its linked outcomes before designing reusable runtime comparators.

## 2026-11-16 - Prepare the paired real validation trial

### Completed

- Defined the next bounded trial in the existing real-workflow setup guide: direct original
  application functions versus the registered generated pipeline, one frozen validation candidate,
  identical input bytes and separate new application-owned artifact destinations.
- Specified provenance/definition bindings, decoded table and metric comparisons, independent
  metric recomputation, narrow metadata exclusions, artifact inventories and synthetic controls.
- Prepared an ignored private worksheet with concrete paths, byte identities, candidate settings,
  required artifacts and pending review/execution fields. Kept private source/data outside Git.
- Preparation rechecked all 29 original-to-staged bindings, 50 published files and the selected
  interpreter's 61 distribution metadata records. Source Git still matches the frozen report and
  the generated artifact destination remains absent. No application function was executed.
- All 74 documentation navigation checks and both repository-wide Ruff checks passed on
  Windows/Python 3.12.14. Runtime source and tests are unchanged in this documentation increment.

### Decisions

- Use exact same-environment deterministic comparisons before introducing reviewed tolerances.
  Record scientific acceptance separately from conversion equivalence.
- Keep trial preparation as an operator workflow while its concrete runtime/comparator requirements
  are still unvalidated. No new empty engine specification, execution API or core dependency.
- Retain every attempt and partial output. Source Git, ambient execution Git, publication bytes,
  installed metadata and actual behavior keep separate evidence scopes.

### Open questions

- Actual orchestration/scientific review and explicit benchmark execution consent remain pending.
  The future bounded harness and its negative controls must be checked before running the pair.
  Figure appearance/equivalence, broader scientific acceptance and the notebook pilot remain open.

### Next step

- Implement/check the concrete private validation harness, obtain review and execution consent,
  then retain the observed artifacts/comparison outcomes linked to the frozen provenance report.

## 2026-11-16 - Explicit original-source and installed-workflow provenance

### Completed

- Verified PR 98 merged with successful CI and started a dedicated branch from updated main.
- Added application-aware publication inventories with raw hashes, byte sizes and generated/
  copied origins. Added a separate capture-workflow-provenance API/CLI requiring explicit
  original source/configuration, generated project, interpreter and a new evidence destination.
- Captured original Git HEAD/status with explicit root and cleared Git environment overrides.
  Disabled fsmonitor and optional locks for these reads. Recorded ambient execution Git separately.
- Verified listed published bytes and original package/project/input bindings. Recomputed prepared
  adapters against their original source and declarations, preserving keyword order from ordered
  step bindings in existing serialized preparations. Recaptured identities before publication.
- Observed installed distribution versions through an isolated standard-library metadata probe
  and retained declared/observed versions for the selected original/generated distributions.
  Preserved pending review and benchmark status in the new report and documented its limits in
  ADR 0018.
- Exercised original/prepared synthetic standard/editable installations, distinct Git repositories,
  dirty contexts, byte/binding drift, interpreter metadata, destination boundaries and new-file CLI.
- Verified 2,837 offline tests on Windows/Python 3.12.14 with 100% coverage of 9,751 statements
  and 2,928 branches. Passed Ruff, strict mypy across 210 files, 74 documentation checks,
  source/wheel builds and the VS Code 1.145.3 host. Built provenance/CLI modules match source
  bytes and nbformat remains the sole engine runtime requirement. Regression checks cover a
  missing JSON input and retaining the selected interpreter's virtual-environment path.
- Reused the user's existing private-copy, installation and read-only authorization for a fresh
  private real-project copy. Its report binds 29 original files to 50 published files and observes
  61 installed distributions. Verified editable installation locations and compatible dependencies.
  The original source Git commit and containing workspace commit are distinct report fields.

### Next step

- Review the proposed orchestration and scientific expectations, then scope a validation-only
  benchmark trial that references the captured source/generation/environment evidence.

## 2026-11-16 - Authorized read-only checks of the installed real-project copy

### Completed

- Received explicit authorization to execute original loaders, inspect the registered pipeline
  and read provenance from the private installed copy. Loaded 2,766 observations and the frozen
  protocol through the original application functions. Dataset fingerprint, version and asset
  match the protocol. The registered pipeline contains the three expected nodes.
- Verified installed application/distribution versions and the copied lockfile hash through the
  application's own provenance function. Retained private package/version and source identities.
- Resolved a Windows application-control refusal for the initial NumPy 2.5.5 binary by selecting
  compatible versions already used by the tested engine environment. NumPy 2.5.2, SciPy 1.18.0
  and scikit-learn 1.9.0 satisfy declared requirements. uv validates all 61 installed packages.
  Recorded the failed initial attempt and successful adjusted runtime in the private report.
- Confirmed that application Git provenance reads the containing execution workspace's commit.
  The original-source commit and observed execution-context commit are recorded separately.
- Verified clean original and engine worktrees after the read-only checks. Benchmark execution
  remains not_run and scientific expectations retain pending review.

### Next step

- Define the original-source Git provenance contract for generated execution, review the proposed
  orchestration and scientific expectations, then scope a validation-only benchmark trial.

## 2026-11-16 - Application-aware orchestration preparation

### Completed

- Verified PR 97 merged with successful CI and started a dedicated branch from updated main.
- Added opt-in preparation schema 1.1 with explicit original application selection. Preserved
  pyproject-relative package layout, raw metadata/resources and selected auxiliary files alongside
  the synthesized adapter, using shared static capture and publication checks.
- Added manifest schema 1.1 distribution evidence and prepared project paths, with pending review
  and original/proposed source provenance. Recaptured project files, deduplicated package files
  and rejected collisions with adapter/review/manifest outputs.
- Extended trusted installation tests through preparation, workflow schema 1.7 generation,
  standard/editable application wheels, real metadata lookup, delivered regressions and Kedro CLI.
  These fixtures reuse locked runtime dependencies.
- Documented the concrete composition in ADR 0017 and updated the roadmap and support references.
- Verified 2,774 offline tests on Windows/Python 3.12.14 with 100% coverage across 9,564
  statements and 2,866 branches. Passed Ruff, strict mypy across 207 files, 73 documentation
  checks, source/wheel builds and the VS Code 1.145.3 host.
- After explicit user authorization, generated a private application copy and Kedro review project
  from the selected real source. The prepared package retains the 23 original files plus its
  proposed adapter, and its workflow plans three calls with one source-order edge.
- Installed both local projects in a dedicated environment using their declared constraints.
  Distribution metadata identifies the expected editable projects and uv validates all 61
  installed packages. The original lockfile is retained as provenance. Scientific expectations
  and application/data execution have their own pending scope.

### Next step

- Review the prepared orchestration, ambient Git provenance and integration settings, then
  establish domain compatibility and scientific/runtime expectations for an explicitly scoped trial.

## 2026-11-16 - Explicit original application distribution capture

### Completed

- Verified PR 96 merged with successful CI, synchronized main and started a dedicated branch.
- Added workflow schema 1.7 application-project selection, immutable static distribution facts
  and source/file identity binding. Preserved raw pyproject metadata, original source layout,
  declared readme/license resources and explicitly selected build/provenance files.
- Staged the original project under application/ through the shared writer and linked its exact
  name/version requirement from the generated Kedro distribution. Added normalized distribution
  collision checks, metadata recapture and generated installation instructions.
- Exercised trusted standard/editable application wheels and generated wheels through offline
  installation, real metadata/resource lookup, delivered node/pipeline regressions and Kedro CLI
  execution. Temporary environments reuse locked development dependencies through a site path.
- Extended local-operation and actual VS Code host previews for application files and manifest
  declarations. Recorded the architecture and installation boundary in ADR 0016.
- Verified 2,760 offline tests on Windows/Python 3.12.14 with 100% coverage of 9,533 statements
  and 2,850 branches. Passed Ruff, strict mypy across 206 files, 72 documentation checks,
  24 Node tests, the VS Code 1.145.3 host and source/wheel builds. Inspected the built engine's
  four application-project modules and its sole nbformat runtime requirement.
- Captured the real application's declarations read-only into a private report. Its 23 source
  files and raw input hashes match previous observations. Original source planning reports the
  absent adopted entrypoint. Build, dependency resolution, execution and human review stay pending.

### Decisions

- Let each application's original backend supply installed distribution metadata from its raw
  project configuration. Preserve source-relative layout through editable installation.
- Record static declarations, build/resolution status and runtime evidence independently.

### Next step

- Review the explicit orchestration and source-bound integration choices, then establish actual
  installation and scientific/runtime expectations for a separately scoped real trial.

## 2026-11-16 - Declared application-owned runtime artifact destinations

### Completed

- Verified PR 95 merged with successful CI, synchronized main and implemented on a dedicated
  branch. Workflow schema 1.6 requires an explicit artifact_destinations mapping, with up to
  eight exact flat-parameter/key/path declarations under portable artifacts/<run_name> paths.
- Required matching configured values and derived declared owners from single consuming calls.
  Kept original source functions, return ASTs, parameter objects and generated business wrappers
  unchanged. Composed a generated callable around owning registered nodes and existing ordering
  adapters, without relaxing source fidelity or mapping single-use guards.
- Added a bounded generated policy marker/digest and runtime checks immediately before the owner:
  matching project context, actual parameter value, regular parent and absent destination.
  Existing files/directories, links/reparse points, marker drift and binding drift are refused.
- Kept generation distinct from execution: it creates no runtime destination and does not inspect
  the original project's artifact folder. Runtime guards reserve/create/delete nothing and add
  no application retry or cleanup. Original application existence checks, writes, exceptions and
  owned partial contents remain intact. Concurrent mutation/direct calls remain outside the guard.
- Added source-ordered synthetic JSON/raw-file loaders, an independent writer/join and typed
  memory result. Default/custom profiles and sequential/threaded runs preserve behavior; pickle
  round-trip checks remain separate from process-runner claims. Negative controls cover path/
  marker drift, existing targets, links, policy size, partial failure and unchanged owned bytes.
- Exported plan/manifest schema 1.5 with declarations/derived owners, unrun runtime checks,
  unverified effect completeness and no reservation. Existing JSON regression contracts reject
  undefined artifact expectations and report missing expectations without fabricated stubs.
- Checked a private real declaration statically, proposing a new path only in the separate
  integration configuration. The original missing entrypoint still blocks planning; source/input
  identities and Git state remain unchanged. Runtime paths were not checked/created; no application
  import/execution or real project generation occurred. Dependencies and scientific review remain open.
- Updated existing references, setup, compatibility, status/roadmap and changelog; indexed ADR 0015.
  Local/VS Code previews expose policy files/owners without executing an application writer.
- Validation passed: 2,704 offline Python tests with 100% line/branch coverage (9,367 statements,
  2,792 branches), Ruff lint/format, strict mypy on 200 files and all 71 documentation checks.
  All 24 Node protocol tests and actual Windows VS Code 1.145.3 host checks passed. No extension
  runtime/protocol change, visual layout review, effect sandbox or runtime approval is claimed.
  Source/wheel builds and generated-wheel policy member checks passed; core remains nbformat-only.

### Decisions

- Treat consumption as declared ownership, not proof of all effects. Validate the exact binding
  before the owning call while preserving original call order and application behavior.
- Keep project publication, application writes and runtime consent separate. Do not precreate
  or reserve a directory that the application requires to be new; retain explicit race limits.

### Open questions

- Original dependency/distribution metadata, adopted orchestration and reviewed scientific/
  artifact/result expectations still gate a real trial. Broader layouts/serializers/comparators
  and complete effect accounting remain further work; actual human pilot review is pending.

### Next step

- Address declared application dependency/distribution metadata and prepare the integration
  for review before any separately scoped real runtime experiment.

## 2026-11-15 - Explicit memory-only final workflow results

### Completed

- Verified PR 94 merged with successful CI, synchronized main and implemented on a dedicated
  branch. Workflow schema 1.5 inherits explicit package/file inputs and accepts the exact target
  memory for its single named final call result. Existing JSON targets and legacy guards remain.
- Rendered an assign-mode MemoryDataset without a result filepath, inferred serializer, dataclass
  extraction or runtime type validation. Original function/return ASTs, result names, source
  ordering and captured input/source inventories stay unchanged.
- Added plan/manifest schema 1.4 result-boundary metadata distinguishing memory/json mode,
  persistence, unverified type and undefined artifact policy. Static local operations/UI previews
  expose configuration facts without executing a workflow or transporting its business object.
- Added a synthetic opaque domain result retaining measurements/protocol references and mutable
  notes. Real Kedro sequential/threaded runs under default/custom profiles preserve the exact
  final object and internal identities. Fresh catalogs have no saved result. Domain exceptions
  propagate; selecting JSON for that same result fails rather than silently falling back.
- Kept JSON-mode shipped regressions working under schema 1.5. Memory mode rejects the existing
  JSON comparator contract and records missing typed-result expectations without invented tests.
- Rechecked the private real declaration read-only: file references and explicit memory output
  validate, while the absent original orchestration still blocks source-bound planning. Original
  source/input identities and Git state remain unchanged. No application import/execution or
  real project generation occurred; artifact/dependency/scientific review gaps remain open.
- Extended existing references, setup, status/roadmap and changelog, and indexed ADR 0014.
  Actual VS Code host checks inspect/preview the new result policy without UI transformation rules.
- Validation passed: 2,653 offline Python tests with 100% line/branch coverage (9,262 statements,
  2,750 branches), Ruff lint/format, strict mypy on 196 files and all 70 documentation checks.
  All 24 Node protocol tests and actual Windows VS Code 1.145.3 host checks passed. No extension
  runtime/protocol change or visual layout review is claimed.

### Decisions

- Preserve an explicitly selected opaque object in the execution catalog, without claiming
  persistence after a process ends or portability to other process runners.
- Keep original source effects unchanged. Memory retention neither suppresses owned artifact
  writes nor establishes a typed oracle, dependency availability or permission to execute.

### Open questions

- Application-owned runtime artifact destinations and dependency/distribution metadata remain
  concrete blockers. Durable result serializers and generated typed comparators need later scopes.
- Actual human pilot review and real scientific/runtime validation remain pending.

### Next step

- Specify and implement the bounded runtime artifact-destination contract, preserving the
  application's refusal of an existing output directory and separating publication from execution.

## 2026-11-15 - Raw file-reference inputs with declared sibling sidecars

### Completed

- Verified PR 93 merged with successful CI, synchronized main and implemented this bounded slice
  on a dedicated branch. Workflow schema 1.4 inherits package preservation/source ordering and
  requires an explicit file_inputs mapping alongside existing JSON inputs.
- Added immutable primary/sibling-sidecar declarations with distinct boundary names, normalized
  contained paths and up to 16 sidecars. Bounded chunk hashing enforces 256 MiB total across
  references without importing readers or decoding data. Links/reparse points, special/missing
  files, directories, source drift and inconsistent inventory bindings block publication.
- Passed raw copies through the shared writer, preserving filenames under per-argument folders.
  Assign-mode catalog data supplies a staged primary path string to the unchanged application
  loader. Plan/manifest schema 1.3 separates raw-byte observations/destinations from unverified
  domain semantics and explicitly records that runtime hash enforcement is not performed.
- Kept old serializers, JSON inputs, package-aware analysis and local envelopes compatible.
  JSON regression contracts reject undefined file-reference fixtures; gap snapshots name missing
  fixtures and no tests/oracles are fabricated. Final outputs still require JSON compatibility.
- Added a synthetic package using original text/metadata/protocol readers and typed intermediates.
  SequentialRunner/ThreadRunner and default/custom naming checks preserve order, reference/type
  identity and source bytes. Missing/incompatible sidecars retain original application errors.
  Static generation copies invalid text bytes without decoding or executing an initializer.
- Verified local operation preview/publication and actual VS Code copy-tree/manifest display.
  Corrected the host fixture to omit its absent regression path and made unexpected host errors
  fail immediately. No extension runtime/protocol or visual layout review is claimed.
- Captured the private real snapshot/sidecar/protocol as two bundles and three files read-only.
  Source/data hashes and Git state remain unchanged; no domain loading, compatibility check,
  application execution or real project generation occurred. Typed result/artifact/dependency
  boundaries and the unreviewed orchestration remain separate requirements.
- Updated existing references, setup, roadmap, status and changelog; indexed ADR 0013.
- Validation passed: 2,624 offline Python tests, 100% line/branch coverage (9,250 statements,
  2,742 branches), Ruff lint/format, strict mypy on 194 files and all 69 documentation checks.
  All 24 Node protocol tests and actual Windows VS Code 1.145.3 host checks passed. Source/wheel
  builds passed; no core runtime dependency was added.

### Decisions

- Preserve raw paths and original domain readers rather than infer data serializers or replace
  scientific validation. File hashes establish byte observations, not a domain fingerprint.
- Keep generated file-fixture tests explicit future work and reject the incompatible JSON
  expectation contract. This slice does not change typed final-result or owned artifact policy.

### Open questions

- Memory-only or serialized final results, application-owned artifact destinations and original
  dependency/distribution metadata still need bounded implementation contracts.
- Actual human pilot review, scientific expectations and real runtime/data validation remain pending.

### Next step

- Implement the chosen typed final-result boundary, then an explicit runtime artifact policy,
  with synthetic checks before any separately scoped real execution proposal.

## 2026-11-15 - Explicit orchestration preparation before typed I/O

### Completed

- Verified PR 92 merged with successful CI and synchronized main, then implemented this bounded
  slice on a dedicated branch. Added explicit immutable schema 1.0 declarations naming one
  regular source package, workflow arguments, ordered calls and a final named result.
- Added `prepare-workflow`: preview by default, optional new-directory publication through
  the shared writer. The result is a raw package copy plus a new forwarding adapter and review
  manifest, not a Kedro project. Existing source-only inspection and faithful conversion remain
  available; a missing original entrypoint still blocks the original conversion path.
- Kept original module/package facts separate from declarations and synthesized adapter facts.
  New instructions own their path/hash/spans; bindings point to observed function IDs/AST hashes.
  Reused exact-signature, bound-name, single-assignment, single-use and final-result checks.
  Inventory drift, source/destination overlap, adapter collisions and overwrite attempts block.
- Checked trusted synthetic loaders/join for call order, original type/reference identity and
  stop-on-error boundaries. After separately supplying JSON I/O/expectations, prepared source
  converts with both naming profiles and passes two shipped pipeline tests. A changed binding
  causes both cases to fail. Preparation never infers tests, persistent serializers or artifacts.
- Rendered the private real-source three-call proposal without publishing a package copy,
  importing/executing application code or changing any of its 23 source files. It remains an
  unreviewed integration proposal with undefined persistent-I/O/artifact policies.
- Extended existing setup/reference/status/roadmap documents and indexed ADR 0012. Specified
  proposed next acceptance requirements for raw file references/sidecars, separate protocols,
  assign-mode domain values, explicit result persistence and application-owned artifact paths.
- Validation passed: 2,577 offline Python tests with 100% line/branch coverage (9,130 statements,
  2,694 branches), Ruff lint/format, strict mypy on 189 files and all 68 documentation checks.
  Source/wheel builds passed; the wheel includes both preparation modules and still declares
  nbformat as its only runtime dependency. No extension/protocol change or visual review is claimed.

### Decisions

- Make new orchestration a separate concrete proposal, never an injected original source fact.
  Conservatively treat all preparation arguments as single-use until I/O/parameter roles exist.
- Keep original application functions and their scientific validation intact. Do not invent
  persistent data coercions, artifact destinations, dependency metadata or runtime approval.

### Open questions

- File-reference/sidecar inputs, explicit memory-only or serialized results, runtime artifact
  ownership and dependency/distribution metadata still need bounded implementation contracts.
- The real proposal's scientific expectations and actual snapshot/protocol match remain unreviewed.
  Actual pilot human review and real benchmark execution remain pending.

### Next step

- Implement explicit file-reference inputs with declared sidecars, retaining application loaders,
  followed by the chosen result/artifact boundary. Validate on synthetic fixtures before proposing
  any explicitly scoped real runtime trial.

## 2026-11-15 - Explicit local source package preservation

### Completed

- Verified PR 91 merged with successful CI, synchronized main and implemented on a dedicated
  branch. Workflow schema 1.3 declares one regular local package containing the selected Python
  module, inheriting ordered-call and flat-parameter rules. Legacy modes retain their serialization.
- Added immutable bounded inventories with raw file identities, AST hashes, syntactic import
  references, excluded caches and explicit compile-only/dependency/metadata statuses. Rejected
  links/reparse points, compiled/special files, invalid module roots and escaping imports.
- Bound selected facts to original module context and document bytes, recomputed functional
  wiring and recaptured inventory before rendering. Copied original package/source/resources
  through the shared writer and included both namespaces in generated wheels. Supporting
  modules are retained opaquely; no runtime import or dependency inference occurs in generation.
- Added a synthetic package with relative imports, internal dataclass and file-relative JSON.
  Real Kedro checks cover two profiles and two results, internal type identity, original module
  locations, pipeline-only shipped expectations and changed-resource negative controls.
  An offline Hatchling wheel build and isolated execution from unpacked wheel contents establish
  source-free inclusion, separately from fresh dependency installation. Typed node oracles remain gaps.
- Rechecked the real package read-only: 23 captured files and an actual selected module without
  an orchestration entrypoint. Planning correctly blocks instead of substituting the older
  in-memory proposal. No real source modification/import/execution or project generation occurred.
- Extended existing references/status/roadmap and indexed ADR 0011. VS Code 0.2.1 labels copied
  data/source/resources as Files to copy and previews the package through existing engine contracts.
  Visual layout review remains unverified.
- Validation passed: 2,508 offline Python tests, 100% line/branch coverage (8,991 statements,
  2,662 branches), Ruff lint/format and strict mypy on 185 files. All 24 Node protocol tests and
  actual Windows VS Code 1.145.3 host checks passed; the 0.2.1 VSIX was packaged.
  All 67 final documentation checks and source/wheel builds passed as well.

### Decisions

- Preserve the original import namespace and raw package bytes; keep supporting modules opaque
  instead of inferring cross-module nodes. Source-only inspection stays context-free.
- Keep dependency installation, original distribution metadata and external files explicit gaps.
  Development-only Hatchling supports offline artifact tests; core runtime remains nbformat-only.

### Open questions

- A reviewed real entrypoint, declared dependencies/metadata, typed dataset/result boundaries
  and artifact ownership remain necessary before complete real-project conversion.
- Actual pilot human review and real data/protocol/benchmark execution remain pending.

### Next step

- Specify the narrow real entrypoint and typed persistent I/O/artifact contracts before another
  bounded implementation. Do not treat static package capture as runtime approval.

## 2026-11-15 - Source-ordered independent functional calls and joins

### Completed

- Verified PR 90 merged with successful CI, synchronized main and implemented the next bounded
  slice on a dedicated branch. Opt-in workflow schema 1.2 now accepts independent named calls
  and joins while retaining source sequencing, single assignment, single-use data/mappings
  and the final named-call result. Schemas 1.0/1.1 keep their linear guard.
- Added recomputed adjacent-call ordering edges when data wiring alone does not establish
  order. The shared renderer validates predecessor IDs, single-output dependencies and private
  argument collisions before publication. A generated importable callable consumes the previous
  assign-mode memory result as an ordering-only input and forwards only original business args.
- Kept original source ASTs, business wrapper signatures, result names, profiles and node
  expectations unchanged. Naturally linear pipelines emit no adapter. Plan schema 1.1 and
  generated manifests distinguish source-order policy/edges from observed function arguments;
  local operation/project settings remain schema 1.0 and analysis remains schema 1.1.
- Added paired synthetic independent-loader/join examples, explicit expectations and checks
  through real Kedro SequentialRunner and ThreadRunner. Traces preserve call order, one-time
  calls, loader-result identity and failure boundaries. A negative control removes the order
  edge and exposes concurrent starts; a separate check proves callable pickle round-trip.
- Delivered pytest pipeline/business-node tests for the join without ordering arguments in
  node cases. Arithmetic regressions produce the expected failures. Static generation with
  an absent dependency and a return-side file call executes neither the source nor that effect.
- Rechecked the private real-workflow proposal read-only: schema 1.2 plans three calls with
  one explicit order edge. Source hashes and Git state stay unchanged. This is an in-memory
  orchestration proposal, not an existing entrypoint or a generated/executed real project.
  Package/import context, typed I/O, protocol/data binding, artifact ownership and expectations
  remain unresolved. Private source/report details are not published in repository examples.
- Added indexed ADR 0010 and updated the workflow/setup/compatibility references, architecture,
  roadmap, current status and changelog. Visual UI layout review remains unverified.
- Validation passed: 2,441 offline Python tests with 100% line/branch coverage
  (8,774 statements, 2,566 branches), Ruff lint/format, strict mypy on 181 files and source/wheel
  builds. All 66 documentation checks, 24 Node protocol tests and real Windows VS Code 1.145.3
  host checks passed, including schema 1.2 inspection/preview and ordering audit metadata.

### Decisions

- Preserve source order instead of assuming loader effects commute. The extra ordering read
  is explicit generated wiring, not an inferred application argument or new dataset contract.
- Keep the data/mapping reuse guard and unchanged business-node interfaces. Do not add general
  DAG inference, parallel optimization, a process-runner guarantee or execution consent.

### Open questions

- Local package/import preservation, declared dependencies, typed domain data/sidecars and
  result/artifact persistence are the next real-project blockers.
- Actual pilot human review, real data/protocol validation and benchmark execution remain pending.

### Next step

- Define a bounded package/import-context preservation slice against the real proposal, then
  address its typed input/output and artifact boundaries before any explicit validation run.

## 2026-11-14 - Flat candidate parameters and a concrete real-workflow proposal

### Completed

- Defined a local read-only proposal for one validation baseline using an existing market
  loader, frozen protocol loader and benchmark node. Recorded source hashes, arguments,
  domain types, provenance sidecar, candidate settings, artifact ownership and unresolved
  expectations. Original source bytes and Git state stayed unchanged; no application import,
  data loading, benchmark execution, tracking, download or final-test scoring occurred.
- Confirmed that the original node module has no orchestration entrypoint. A proposed
  entrypoint inspected in memory passes function analysis but still fails the linear planner
  on its independent second loader. File presence does not verify protocol/data compatibility,
  and a placeholder JSON output does not provide a serializer for a domain result object.
- Added opt-in workflow configuration schema 1.1 for flat string-keyed mappings of finite
  scalar values. Settings store immutable pairs and export fresh JSON objects. Scalar schema
  1.0 and local-operation/project-settings schema 1.0 remain compatible. The shared parameter
  renderer and writer are reused; no dependency or generic project framework was added.
- Kept mapping parameters single-use across entrypoint calls, including duplicate arguments
  in one call. Repeated parameter loads could alter mutation/identity behavior. A mapping can
  flow as a returned value through existing assign-mode memory datasets; scalars remain reusable.
- Added paired synthetic candidate examples, explicit pipeline/node expectations, negative
  controls, real Kedro/profile checks, a mutable-mapping identity check and shipped pytest
  checks that detect changed candidate values. Regression overrides use the selected workflow
  schema; nested mappings and arrays remain unsupported. Local operations and actual Windows
  VS Code inspection/preview checks accept the new workflow settings.
- Added the indexed real-workflow setup guide and updated existing contracts, ADR 0006,
  compatibility, architecture, status, roadmap and changelog. Private source/path details and
  the actual proposal remain local ignored artifacts rather than public repository examples.
- Validation passed: 2,393 offline Python tests, 100% line/branch coverage (8,741 statements,
  2,548 branches), Ruff lint/format, strict mypy on 179 files and source/wheel builds. After
  adding the guide, all 65 documentation checks passed. All 24 Node protocol tests and real
  Windows VS Code 1.145.3 host checks passed. Visual layout review remains unverified.

### Decisions

- Address the real candidate dictionary through the existing functional configuration before
  broadening graph, source-package or typed-I/O contracts. Flat mappings are sufficient for
  this first observed boundary; do not add arbitrary recursive settings or infer scientific rules.
- Preserve the independent-loader guard. Scientific protocol settings remain separate from
  candidate choices, and project publication remains separate from runtime artifact writes.

### Open questions

- Independent-loader/fan-in order and effects, package imports/dependencies, typed data plus
  sidecar loading, domain-result persistence and application-owned artifacts remain unresolved.
- The actual snapshot/protocol binding and benchmark expectations are not runtime verified.
  Complete real-project conversion and actual pilot human review remain pending.

### Next step

- Define an explicit ordering/effect contract for independent loaders and their join, using
  synthetic controls before local package/typed boundary work or any real validation run.

## 2026-11-14 - Preserve terminal expression returns in functional blocks

### Completed

- Extended deterministic functional inspection to one terminal return with an explicit value,
  retaining the existing straight-line body, binding, call-target and dependency checks.
  Schema 1.1 records an AST-normalized `return_expression` separately from observed named
  outputs. Expression results receive no fabricated variable, dataset name, type or arity.
- Kept generated called functions/helpers unchanged at the AST level through the existing
  relocation/renderer/writer path. Added paired script/notebook examples for direct arithmetic
  and library-call returns, reusing the explicit JSON I/O and regression expectations.
- Checked real Kedro results for both source formats, default/custom profiles and three numeric
  cases. Shipped pytest node/pipeline expectations passed for the new examples. Additional
  controls preserve mutable receiver identity, internal helper calls and one-time call ordering.
- Added negative checks for unsupported return expressions, unresolved globals, local binding,
  recursion, indirect targets, tampered return facts and expression-returning entrypoints.
  Static generation with an unavailable dependency and a return-side file call creates no
  side-effect marker and does not import the dependency.
- Re-inspected the same user-selected Python ML source without execution or modification.
  Its three BL003 return blockers are gone: inspection is complete, with three call-effect
  warnings and three annotation warnings. Source hash and Git state remain unchanged.
- Validation passed: 2,344 offline Python tests with 100% line/branch coverage
  (8,719 statements, 2,536 branches), Ruff lint/format and strict mypy on 177 files.
  All 64 documentation checks and source/wheel builds passed.
  All 24 Node protocol tests and real Windows VS Code 1.145.3 host checks passed, including
  expression-return inspection/preview with a schema 1.1 analysis inside a schema 1.0 envelope.

### Decisions

- Version the functional inspection facts as 1.1 because return metadata and the meaning of
  empty observed outputs have expanded. Recompute structure fingerprints; local-operation,
  workflow configuration and original notebook conversion schemas stay unchanged.
- Keep entrypoint naming and linear wiring explicit. Supporting expression-returning helpers
  does not infer orchestration, multi-file source, domain-object serialization or dependencies.

### Open questions

- Complete conversion of the real project still needs reviewed workflow/I/O configuration,
  multi-module support and typed dataset boundaries. A passing inspection is not runtime proof.
- Actual pilot human review remains pending; no live provider or user-project execution occurred.

### Next step

- Specify one bounded real workflow and its I/O, then address its concrete module/type blockers
  with synthetic regression fixtures before attempting real-project generation.

## 2026-11-14 - Guided local configuration and inspection before workflow setup

### Completed

- Added a native VS Code configuration wizard for project/source selection, notebook
  interpretation, package naming and existing optional workflow, profile and regression
  files. The shared Python loader and inspection operation validate settings and source
  before exclusive creation of a new JSON configuration. Existing files are not overwritten.
- Allowed functional inspection without workflow I/O settings. Planning and generation
  still require them and report LO001 before publication. The wizard saves blocked source
  inspections so users can review diagnostics before specifying workflow boundaries.
- Preserved interpreter selection when the chosen project is outside the open workspace.
  Bumped extension packaging to version 0.2.0 and updated existing guides and architecture
  records. The local VSIX built successfully with no added runtime dependencies.
- Inspected a user-selected, multi-module Python ML project without executing or modifying
  its source. Its three functions return expressions directly and each receives BL003;
  this is evidence of a current conversion boundary, not a successful conversion or a
  reason to silently rewrite source logic. Source hashes and Git state remained unchanged.
- Validation passed: 2,291 offline Python tests with 100% line and branch coverage
  (8,715 statements, 2,534 branches), Ruff lint/format, strict mypy on 177 files,
  documentation checks, source/wheel builds, 24 Node protocol tests and Prettier.
- Real Windows VS Code 1.145.3 extension-host checks passed for wizard defaults,
  source interpretations, optional files, cancellation, invalid settings, no overwrite,
  inspection without workflow settings, projects outside the workspace and the existing
  inspection/preview/generation commands. Visual layout review remains unverified.

### Decisions

- Keep configuration collection in the interface and interpretation, validation and
  generation in the shared engine. Optional referenced settings contents are validated
  by planning/generation; selecting them does not establish executable workflow consent.
- Separate initial source inspection from workflow I/O configuration. Do not invent I/O
  boundaries or regression expectations for unsupported real source.

### Open questions

- Direct expression returns, cross-module dependencies and typed domain objects in the
  inspected project exceed the current functional conversion subset.
- Actual pilot human review and any live provider/execution consent remain pending.

### Next step

- Choose a bounded engine extension grounded in the observed expression-return cases,
  preserving source fidelity and explicit workflow I/O before attempting real conversion.

## 2026-11-14 - Initial VS Code operation interface

### Completed

- Added a native Explorer view with configuration/interpreter selection, normal JSON editing,
  static inspection and diagnostics, read-only file previews, operation reports and confirmed
  generation into a new directory. The extension composes the existing Python project CLI.
- Added isolated process invocation with separate arguments, response limits, cancellation,
  request serialization and schema/status/path/content-hash checks. The existing engine
  owns source interpretation, rendering and contained/no-overwrite publication.
- Added locked TypeScript tooling, 24 passing protocol tests, real VS Code extension-host
  checks and VSIX packaging. Actual host checks passed on Windows with VS Code 1.145.3,
  including read-only user typing, canceled generation, confirmed generation, procedural
  notebook commands and blocked diagnostics. The VSIX contains the manifest, license,
  README and compiled adapter, with no Node runtime package dependencies.
- Added the extension CI job with locked core-only Python setup, Node 24, pinned VS Code
  host checks under Xvfb and an installable VSIX artifact. Linux CI results are separate
  from the observed Windows run.
- Added indexed installation/reference guidance and ADR 0009. Updated current capabilities,
  roadmap, architecture, compatibility, README and changelog for the first interface.
- Python-side checks passed Ruff, format, strict mypy and 124 documentation/local-operation
  tests. Node compilation, all 24 protocol tests and Prettier checks passed.

### Decisions and limits

- Interpreter selection and existing JSON settings form the first setup path. Additional
  source/profile wizards and automatic Python-extension integration follow observed user needs.
- Generation refreshes planning and confirms the destination, then recomputes current saved
  inputs. Review-hash binding and ML project execution retain their separate future contracts.
- The installed VS Code executable was locked by an updater, so host checks used the isolated
  pinned archive. The harness removes inherited Electron Node mode. Read-only behavior is
  verified through the actual editor typing command.
- Native visual capture remained unverified after the Windows helper rejected the portable
  window handle and subsequent attempts were stopped through the tool's Escape signal.
  Automated extension-host checks completed successfully.
- The existing synthetic pilot still awaits independent human review.

### Next step

- Try the packaged extension on a user-selected project and simplify configuration/interpreter
  setup from observed friction before extending operations or existing-project patching.

## 2026-11-14 - Explicit local operation contracts

### Completed

- Added immutable local project settings, typed inspect/plan/generate requests/results and
  JSON envelopes composing both existing deterministic engines. Local JSON references the
  existing workflow/profile/regression schemas; it does not replace them or select providers.
- Added `project inspect|plan|generate` and root Python exports. Settings resolve their root
  from the configuration file; other file settings, catalog inputs and destinations stay
  contained. Direct API requests recheck paths when invoked. Unknown/duplicate fields,
  invalid kinds/versions, oversized configuration and existing destinations remain visible.
- Extracted functional rendering from publication with recomputed captured-source wiring
  validation. Shared writer validation now supports read-only previews of the exact rendered
  files and input identities. Generation accepts no cached plan and recomputes current inputs.
- Tests compare file bytes with existing generators, inspect both source kinds, exercise CLI
  root anchoring from another CWD, reject invalid source drift, tampered plans, external input
  copies/resolved path drift, preserve existing files and prove static generation with an
  unavailable application import. Subprocess tests execute the five shipped regressions for
  both functional formats with a custom profile, keeping generation snapshots unchanged.
- Added two working local configuration examples, indexed reference/ADR 0008, and updated
  status, architecture, roadmap and release notes. Core runtime dependencies remain unchanged.
- Final verification passed 2,289 offline tests on Python 3.12.14 in 444.25 seconds, with
  100% line/branch coverage (8,717 statements, 2,536 branches, 94 modules). This includes
  60 local-operation unit cases and two real shipped-suite subprocess cases. Ruff, strict
  mypy (177 files), all 62 documentation checks and source/wheel builds passed. The built wheel
  includes the four operation modules and still declares nbformat as its only runtime dependency.
- Both source kinds also produced previews in locked core-only Python 3.11/3.13 environments,
  explicitly checking that Kedro and pytest were not installed. These are static checks,
  separate from the existing trusted-example installation/bootstrap evidence.

### Decisions

- This new operation boundary explicitly treats project_root as the working root for copied
  procedural catalog paths; the old procedural API retains its prior relative-path behavior.
- New-file previews are review snapshots, not approval tokens or proofs of execution.
  Publication binds no prior review hash; concurrent filesystem races retain existing limits.
- No UI, model call, source execution, dependency installer, general ProjectSpec or existing
  project patching is introduced. The actual synthetic pilot's independent review is pending.

### Next step

- Select and prototype the first local app or VS Code surface using these operations, starting
  with settings/source inspection and file previews, then an explicit UI publication contract.

## 2026-11-14 - Fresh-environment generated-project bootstrap

### Completed

- Added an explicit developer check for the committed functional example, in script/notebook
  form with default/custom profiles. Each case builds the real wheel, installs its test extra
  in a new standard venv, verifies site-packages imports and absence of the conversion engine,
  then runs the five shipped regressions and normal Kedro CLI against a source-free project
  copy. The expected persisted result is 6.0; input/parameter files are preserved.
- Bootstrap exposed a real CLI failure: `conf/local` was missing even though the emitted
  regression suite passed. The shared renderer now includes it. Generated packaging explicitly
  declares Hatchling/source-package inclusion and uses the CSV connector extra instead of all
  pandas dataset integrations (53 resolved runtime/test packages instead of 103 in this run).
- Added a separate Linux CI bootstrap matrix for Python 3.11/3.12/3.13, generation with only
  locked core dependencies, and retained logs, JUnit and version/hash evidence even on failure.
  Offline pytest does not install packages or run this network-dependent check.
- Updated status, compatibility, architecture, roadmap and generated-test instructions. Tooling
  is included in strict mypy scope; the core runtime dependency surface remains unchanged.
- All twelve Windows bootstrap cases passed: four variants on Python 3.11.16, 3.12.14 and
  3.13.14, each with five passing regressions and persisted CLI result 6.0. Fresh resolution
  selected Kedro 1.8.0, kedro-datasets 8.1.0, pandas 2.3.3, scikit-learn 1.9.1 and pytest 9.2.0.
  Linux CI results remain separate. Focused checks passed 80 generation/regression tests and
  91 documentation/scaffold checks; Ruff, strict mypy (171 files) and distribution build passed.
- The final complete offline suite passed 2,225 tests in 417.50 seconds on Python 3.12.14,
  with 100% line/branch coverage (8,484 statements and 2,476 branches across 90 modules).
  A preliminary run overlapped scaffold edits and produced invalid coverage line mappings;
  the final run used stable source files and satisfied the unchanged coverage gate.

### Decisions

- Dependency resolution is fresh against generated ranges; installed artifacts may be cached.
  Runtime reports identify observed versions, without claiming a generated dependency lock or
  universal installation support. Generation itself remains static and never runs this check.
- Only the committed trusted example is executed. No arbitrary-source runner, user-code
  sandbox, provider call, pilot review approval or production-readiness claim is introduced.
- Windows application control blocked uv-created interpreter launchers. Standard-library venv
  with CPython launchers worked. An early smoke run also hit Windows' default pytest temporary
  directory permissions; an explicit contained basetemp resolved that tooling failure.

### Next step

- E4: define typed operation requests/results and local configuration around existing engine
  tasks, keeping transformation rules in the engine before choosing the first UI surface.

## 2026-11-13 - Explicit regression tests shipped with functional projects

### Completed

- Added a bounded immutable JSON expectation contract with exact workflow/node argument
  binding, duplicate/unknown-field rejection, finite JSON values, size/depth/case limits and
  canonical identity. Expected results are supplied independently; generation never imports
  source or executes it to infer an oracle.
- Functional generation now always emits a gap snapshot and TESTING.md. With an explicit
  contract it also ships standalone pytest node/pipeline tests, case data, an optional pytest
  package extra and test/source paths. CLI/API selection leaves workflow/procedural schemas
  and core runtime dependencies unchanged.
- Shipped pipeline tests use real registration/catalog I/O in temporary directories, supplied
  parameters and guarded generated JSON paths. Supplied node cases use copied inputs. Missing
  node expectations remain explicit instead of creating passing or skipped stubs; generation
  status and unauthenticated review remain separate from later pytest execution.
- Added the three-case example and executed the emitted suites in fresh Python processes for
  both source formats and default/custom profiles. Five assertions/tests pass per full example;
  pipeline-only contracts produce three tests with node gaps. Independent code/oracle/path
  negative controls cause four/one/three failures respectively. Source input/config files remain
  unchanged and invalid catalog paths do not create external output files.
- Updated roadmap, current status, architecture, the workflow reference and indexed ADR 0007.
- Focused validation passed 49 tests with 100% coverage of the two new modules (118 statements,
  46 branches). Ruff, formatting, strict mypy across 170 files and source/wheel builds passed.
  Mypy used the previously validated locked isolated environment with project dependencies.
  Final complete offline validation passed all 2,225 tests in 459.95 s on Python 3.12.14,
  with 100% line/branch coverage (8,484 statements, 2,476 branches, 90 modules). The two new
  regression modules were verified in the built wheel. No fresh-installation claim is made.

### Decisions

- This is the first E3 increment for linear functional projects only. Exact canonical-JSON
  comparison distinguishes booleans/integers/floats and does not silently introduce tolerance.
- Generation snapshots identify supplied expectations and gaps; they do not authenticate
  review, prove business intent or claim tests have run. Editing/running emitted tests does
  not automatically update that generation snapshot.

### Open questions

- Fresh dependency installation/bootstrap, richer comparators/error expectations and tests for
  procedural notebook conversion still need separate increments. The new subprocess evidence
  reuses development dependencies and is not fresh-installation or per-scenario isolation proof.
- Independent human review of the existing whole-notebook pilot remains pending.

### Next step

- Verify installation and execution of a generated project's shipped tests in a clean environment
  and define reproducible CI/bootstrap evidence without claiming unprovided business expectations.

## 2026-11-12 - Linear functional workflows generate checked Kedro projects

### Completed

- Added an explicit versioned workflow configuration for a selected entrypoint, contained JSON
  input files, finite scalar parameters and one persisted JSON output. Planning recomputes
  functional analysis and rejects unsupported source, drift, invalid argument binding,
  reassignment, fan-out and independent branches before publication.
- Added `plan-workflow`/`generate-workflow` commands and Python APIs. Original instruction ASTs
  are retained in a normalized module, with captured source and per-statement destinations in
  the workflow manifest. Only entrypoint calls become node wrappers; helper calls stay inside
  owning functions. No fake notebook cells or automatic source execution are introduced.
- Extracted the existing validated Kedro renderer from publication and reused it, profiles and
  the shared staging writer. Assignment-mode intermediate datasets preserve object identity;
  the single-use linear chain preserves order. Persisted output catalog entries are added
  after graph rendering to avoid treating them as pre-existing inputs and renaming results.
- Added paired script/notebook examples, real JSON catalog execution for three hand-specified
  cases under default/custom profiles, call-count/order assertions and a separate mutable-list
  identity/internal-helper case. Updated roadmap, status, architecture, compatibility and ADR 0006.
- Final focused validation: 131 functional/documentation tests passed; all three new modules
  reached 100% line/branch coverage (186 statements, 56 branches). Ruff, formatting, strict mypy
  across 166 files and source/wheel builds passed. The main Windows mypy launcher/extension was
  initially blocked; a locked isolated environment using the project's dependency interpreter
  completed the unchanged type checks without weakening configuration or changing dependencies.
- An initial complete-suite run reported 2,156 passing tests, ten failures and four setup errors
  with notebook timeouts/worker failures, while reaching 100% coverage. The four affected
  end-to-end conversions then passed independently; all 35 targeted worker/notebook/pilot
  regressions also passed. The final complete offline run passed all 2,174 tests in 370.72 s
  on Python 3.12.14, with 100% line/branch coverage (8,359 statements, 2,428 branches, 88 modules).
  The built wheel was also checked to contain the new functional modules.

### Decisions

- Deliver the bounded E2 case with explicit JSON boundaries and source-derived wiring before
  generalizing DAGs or project models. Runtime imports/effects, input JSON schemas and arbitrary
  output serializability are not proven by static acceptance or fixture comparisons.
- E3 remains the next milestone: reviewed observable contracts and tests delivered inside
  generated projects. No fresh dependency-installation, live model or human-review claim.

### Open questions

- Broader datasets, branching/alias contracts, multi-file dependencies and more realistic ML
  workflows need their own source-accounting and behavioral cases.
- Independent human review of the existing complete-notebook pilot remains pending.

### Next step

- Add reviewed observable contracts and generated-project regression tests, retaining missing
  business expectations as explicit gaps rather than automatically validating generated logic.

## 2026-11-06 - Explicit functional inspection for Python and notebooks

### Completed

- Added immutable source units, statement accounting, function interfaces, reference/call
  dependencies and static diagnostics for a bounded explicit-function subset. The pure analyzer
  shares AST primitives with the existing notebook analyzer without changing conversion schemas.
- Added real Python-file and notebook-cell frontends, preserving document/text identities,
  encoding, source and line/UTF-8-column provenance. Python files are read once with a 1 MiB bound;
  notebooks retain existing loader behavior and physical cell IDs.
- Exposed `analyze_functional_blocks_path` and `inspect-blocks` JSON inspection. Unsupported
  constructs remain visible and block completeness; no source/dependency execution or provider
  call is introduced. Added paired script/notebook examples with matching static fingerprints.
- Updated status, roadmap, architecture, compatibility and indexed reference/ADR 0005.
- Python 3.12.14 full offline validation: 2,096 tests passed with 100% line/branch coverage
  (8,144 statements, 2,364 branches, 85 modules). After the final multiline-decorator span
  refinement, all 108 functional/documentation checks passed; the three functional modules
  retained 100% coverage (269 statements, 74 branches). The final offline unit suite passed
  2,052 tests (47 integration/end-to-end cases deselected). Ruff, formatting, strict mypy and
  source/wheel builds passed. These are deterministic development checks, not runtime evidence
  for the paired workflow.

### Decisions

- E2 is split into analysis/provenance first, then explicit entrypoint/data wiring and checked
  Kedro generation. Function-reference edges are not a dataset DAG; static fingerprints and
  `complete` do not prove behavior or authorize execution.
- Keep `NotebookFacts`, `ConversionPlan` and source-accounted notebook conversion separate.
  No fake notebook cells, universal project specification, new runtime dependency or UI layer.

### Open questions

- Define the narrow workflow entrypoint, input/output wiring, import handling and source
  accounting needed by the next generator adapter. Arbitrary Python, procedural cell splitting,
  multi-file reconstruction and generated-project tests are still outstanding.
- Independent human review of the whole-notebook pilot remains pending.

### Next step

- Generate a checked Kedro project from the paired explicit-function workflow and compare
  reviewed observable behavior for notebook and script presentations; keep E2 open until then.

## 2026-11-06 - Shared-engine roadmap and first source-accounting guard

### Completed

- Recorded the shared-engine/operation/interface direction in ADR 0004 and the existing vision
  and roadmap. The intended product is a local app or VS Code extension with local configuration;
  UI choice stays open. Next slices cover functional blocks/Python input, generated-project tests,
  local operation interfaces, existing-project standards/refactoring and prompt-based scaffolding.
- Added a separate immutable schema-1.0 source audit: one record per parsed statement, supplied
  notebook identity, plan fingerprint and explicit destination/failure. Reused existing plan
  validation and deterministic parameter extraction; checked task AST/order/cell provenance,
  imports, catalog relocation, selected parameter values/bindings and source dependency interfaces.
- Enforced the guard in high-level notebook planning, preserving passing plan bytes and adding
  blocking diagnostics for omissions/drift. Exposed read-only `audit_conversion_source` and optional
  `source_facts` enforcement for direct generation. No existing facts/plan/artifact schema changes.
- Fixed catalog-backed variable rewrites: exclude loader statements rather than every later write
  of the catalog symbol; seed renderer versioning with catalog inputs. A real CSV/assignment/metric
  pipeline now executes with distinct original/rewritten dataset names. Resolved output collisions
  fail before publication instead of creating ambiguous graph producers.
- Initial regression execution encountered four Windows final-rename refusals (632 tests passed);
  one refusal recurred on targeted retry. Added at most three attempts for Windows errors 5/32/33,
  rechecking destination existence before every rename. Writes/copies/providers/execution are not
  retried, and permanent/non-Windows/other errors remain visible. Tests cover success, exhaustion
  and a concurrent destination appearing between attempts.
- Added source-omission, import/body/provenance drift, catalog-option/binding, parameter and
  graph negative controls, no-I/O evidence, API/CLI refusal tests and an audit-schema contract.
  Updated reference/compatibility/status/agent documents and indexed new references/ADR.

### Verification

- Final targeted audit/writer/generator/schema/documentation/CSV execution suite: 169 passed,
  with 100% line/branch coverage of the audit and writer modules (237 statements, 74 branches).
- Ruff and strict mypy pass on 156 source/test files.
- Complete offline Python 3.12.14 suite: 2,045 passed in 448.94 seconds, with 100% line/branch
  coverage (7,861 statements, 2,288 branches, 81 completely covered files). Formatting and
  source/wheel builds pass; the new audit module/reference/ADR are included in distributions.
  Other Python versions were not rerun locally; no real model was called.

### Decisions and limitations

- Work is isolated on `feat/conversion-source-accounting`; review/merge remain separate.
- This is an initial source-accounting/name-flow slice, not a universal workflow representation,
  complete side-effect/alias model, runtime-equivalence proof, UI or general refactoring engine.
- Unsupported standalone assertions/effects and mixed cells block rather than being silently
  dropped or automatically repaired. Low-level planners remain proposals; absent supplied source
  facts, direct generation cannot establish source completeness. Audit JSON is not approval.
- Preserve the pending independent human pilot review, historical benchmark evidence and strict
  node-code fidelity checks. No real model calls or new foundation-model/backend infrastructure.

### Next step

- Review this engine increment, then prove shared functional blocks with a structured Python
  frontend alongside notebooks. Continue the independent-review/authorized-real-project evidence
  stream; derive the next representation and interface contracts from those concrete cases.

## 2026-11-06 - Initial versioned Kedro architecture profiles

### Completed

- Added immutable schema-1.0 profiles with explicit identity/version, one pipeline name and
  an optional function/node prefix. Strict bounded UTF-8 JSON loading rejects unknown/duplicate
  fields and unsupported conventions; no provider, runtime package import or template execution.
- Added matching CLI `--architecture-profile` selection for review/generation and public Python
  configuration/loading APIs. Profile resolution preserves the original plan and reports invalid,
  normalized duplicate and import/builtin-shadowing names before output publication.
- Kept source bodies/interfaces, dataset versioning and parameter identities intact. Omitted
  profiles preserve existing inventory/bytes; explicit profiles add an architecture-profile manifest
  with normalized configuration/hash and stable task/source-name/cell/statement mappings.
- Added a reusable team-training example, schema contract, strict-loader/name regressions,
  byte-identical explicit-default checks, AST/body/configuration preservation and reproducible
  custom generation. The complete draft pilot matches all declared observables under the example
  profile while loading its actual catalog CSV. Its independent human review stays pending.
- Added an indexed guide and ADR 0003; synchronized architecture, status, roadmap, vision,
  changelog and agent instructions with the implemented slice and its remaining limitations.

### Verification

- Targeted generation/profile/reporting/CLI suite: 121 passed, with 100% line/branch coverage of
  the new profile module. The custom complete-pilot regression passed independently.
- Final profile/schema/documentation checks: 105 passed. Ruff and strict mypy (152 files) pass.
- Complete offline Python 3.12.14 suite: 1,990 passed in 492.55 seconds, with 100% line/branch
  coverage (7,658 statements, 2,226 branches, 80 completely covered files). Source/wheel builds
  and final formatting pass; the wheel contains the profile module and the source archive
  contains the guide/example. Other Python versions were not rerun locally; no real model ran.

### Decisions

- Work is isolated on `feat/kedro-architecture-profiles`; review and merging remain separate.
- Derive generated names from stable task IDs without renaming plan tasks, datasets, parameters
  or business variables. Keep legacy output unchanged unless profiles are explicitly selected.
- Metadata declares configuration/source mappings, not signed review, full source-byte binding,
  an immutable version registry, arbitrary-notebook equivalence or enterprise compliance.
- Multi-pipeline decomposition, general layout/templates, broader standards, greenfield
  specifications and live model experiments remain outside this increment.

### Next step

- Review this profile slice and obtain the actual independent pilot review. Apply approved
  conventions to an authorized real project before broadening standards or shared project models.

## 2026-11-06 - Product alignment and dependable Kedro generation

### Completed

- Aligned the existing vision/roadmap with two entrypoints: existing-project transformation
  and future greenfield generation. Prioritized reliability, reviewed project evidence,
  minimal Kedro profiles and a first specification-driven slice before enterprise infrastructure.
- Added root agent instructions and ADR 0002, indexed both, and corrected architecture examples,
  current module boundaries and the distinction between implemented and proposed capabilities.
- Made the public generator enforce plan validation and reject keyword node/package names.
  Rendered Python is compiled without execution; syntax and parameter-rendering failures precede I/O.
- Added a shared writer with relative/nonoverlapping target checks, Windows alias/device checks,
  regular source-file preflight, private same-filesystem preparation, destination rechecks and
  rename publication. Routine write/copy/publish failures clean temporary preparation and raise
  `ProjectGenerationError`; existing destination content is preserved when observed.
- Added direct API regressions, no-execution checks, missing/invalid copy sources, traversal,
  collisions and simulated write/copy/publication/concurrent-destination failures. Documentation
  navigation now includes `AGENTS.md`.

### Verification

- Targeted final generator/writer/plan/documentation suite: 120 passed.
- Ruff lint/format, strict mypy (147 source/test files) and source/wheel builds pass.
- An initial complete run passed all 1,917 collected tests, but its coverage result was invalidated
  by editing the writer while that run was active. The final fresh Python 3.12.14 suite passes
  all 1,925 tests in 453.66 seconds with 100% line/branch coverage (7,541 statements, 2,192 branches,
  79 completely covered files). No real provider was called; other Python versions were not rerun.

### Decisions

- Work is isolated on `feat/generation-reliability-product-alignment`; merging is deferred to review.
- Preserve the generated project layout and deterministic computational transformations. Profiles,
  a common project representation, greenfield generation and integrations remain future work.
- Do not promote the actual pilot's pending human review, run a model, change source fixtures,
  weaken AST-fidelity validation or reinterpret historical measurements.
- Publication checks are not filesystem locks, crash-durability guarantees or an OS sandbox.
  New parent directories or abruptly interrupted staging may remain; runtime/environment
  verification and full semantic source coverage remain separate requirements.

### Next step

- Review this bounded reliability/documentation milestone before merging. Obtain the actual
  independent pilot review and define the first concrete architecture-profile conventions.

## 2026-10-27 - Offline reviewed notebook campaign preflight

### Completed

- Added a separate draft campaign envelope tying operator-accepted review, reference artifact,
  sources/catalog/data, hand expectations, worker configuration and supplied Ollama metadata to
  one fixed, ordered body request per task and one complete-pipeline attempt budget.
- Frozen exact proposed chat JSON and byte hashes: prompt, schema, assembly, parameter-evidence
  and validator versions, model, loopback endpoint, requested generation options and budgets.
  Context/prediction budgets must be explicit, positive and compatible with advertised capacity.
- Added exclusive campaign directories, existing-format body captures, reference/proof/source
  rechecks before reservations and raw/error publication without parsing the new outcomes.
  Inventory summaries retain every planned, reserved, published and unfinished request. Complete
  inventory is not static readiness, behavioral success or evidence of actual provider dispatch.
- Added synthetic gate/fake-provider tests reusing the existing review fixture. Tests cover exact
  request reconstruction, rehashed request tampering, changed evidence/model settings, unknown
  identities, incompatible context, bounded files, duplicate writes and publication interruption.
- Added a dedicated indexed protocol document and updated current status, roadmap and related
  evaluation documents without promoting existing roadmap checkboxes or changing measurements.
- Verified the final complete Python 3.12.14 suite: 1,872 passed with 100% line/branch coverage
  (7,507 statements, 2,186 branches, 78 completely covered files). The new module contributes
  131 statements and 28 branches, fully covered by 44 added synthetic campaign cases.
- Verified the deterministic Python 3.13.14 suite with the installed Microsoft Store interpreter:
  1,827 passed, 45 deselected, with the same 100% line/branch coverage. Restored the locked
  Python 3.12.14 development environment afterward (98 installed packages).
- Initial complete execution had two existing Jupyter import-cell timeouts (1,870 passed,
  2 failed, still 100% coverage). All four existing end-to-end tests then passed separately
  in 21.64 seconds; the subsequent complete run passed without changing their 60-second timeout.
- Ruff check/format and strict mypy pass (145 source/test files); 48 documentation navigation
  checks pass. Source distribution and wheel build successfully and include the campaign module.

### Decisions

- Keep this an offline preflight/capture increment. No HTTP or inference dispatcher, worker,
  automatic retry/resume, metadata refresh, CLI or conversion-default change. Prompts, strict AST
  validation, provider behavior, original fixture metadata and historical formats stay unchanged.
- Actual independent human review of the pilot is still pending. Synthetic declarations test
  gates only; they neither authenticate a reviewer nor approve the fixture. Supplied metadata
  remains an advertisement, not effective inference options or a freshness attestation.
- Reuse existing review and capture validators; do not duplicate artifact parsing. Inspection
  revalidates reference static evidence but never parses or executes newly collected outcomes.
- Directory creation is not transactional. Partial layouts fail closed; no overwrite/resume is
  added. Capture files have a 16 MiB hard ceiling, with independent per-file/request limits.
- The separate execution ledger is not automatically attached. A campaign inventory describes
  one directory, not an authenticated registry of every experiment or an enforced global budget.

### Open questions

- Windows Application Control refused the installed Python 3.11.16 process (OS error 4551),
  through both the pytest launcher and `python -m pytest`. No 3.11 result is claimed for this
  increment, no security policy is changed and no alternate interpreter is downloaded. The
  existing Linux PR matrix remains responsible for confirming this version.
- Real review, current/post-generation model samples, renewed provider/execution consent,
  request dispatch and linked all-attempt execution evidence remain separate next gates.

### Next step

- Implement an offline-tested dispatcher that consumes the frozen request bytes, enforces renewed
  consent and records controls before/after collection, then links complete capture to execution
  accounting. Do not start actual model calls until independently reviewed pilot evidence exists.

## 2026-10-23 - Metadata-only notebook Ollama identity controls

### Completed

- Added a separate draft Ollama controls API with five recorded metadata responses: server version
  and model inventory before/after one model-details query. Offline reconstruction retains exact
  UTF-8 JSON strings, selected-target fingerprints and the complete show fingerprint.
- Separated caller-requested temperature/seed/context/prediction controls, advertised opaque model
  parameters/context capacity and explicitly unknown effective inference settings. These metadata
  requests neither apply generation options nor load, download, invoke or choose a model.
- Added consent before collection I/O, literal loopback normalization, proxy bypass and refused
  redirects. Duplicate selected models, disagreeing aliases, cloud-style tags, reported remote
  mappings, malformed metadata and transport errors fail closed without retries.
- Shared the existing version/digest decoder while leaving legacy transport, node provenance and
  artifact formats unchanged. Added bounded exclusive publication, strict JSON/shape checks and
  reconstruction of all derived fields; rehashing a false summary does not bypass those checks.
- Added identity-only compatibility checks for known stable version/digest samples, selected model
  metadata, requested options and endpoints. Explicit context requests require sufficient known
  advertised capacity. Effective settings remain unknown even when this identity gate passes.
- Added five additional refusal cases during final review and centralized the same remote-marker
  check for every recorded response, so offline reconstruction cannot bypass the collector's policy.
- Verified 97 metadata-only tests with 100% line/branch coverage of the new module
  (208 statements, 68 branches).
  All metadata and HTTP openers are synthetic; no actual installed model/server was queried.
  Ruff and strict mypy pass on 144 source/test files.
- Verified the complete final Python 3.12.14 suite: 1,827 tests passed with 100% line/branch coverage
  (7,376 statements, 2,158 branches, 77 completely covered files). Existing pilot, worker,
  review and ledger tests remain unchanged and pass without model calls.
- Verified the final deterministic suites on Python 3.11.16 and 3.13.14: 1,782 passed and
  45 deselected on each, with 100% line/branch coverage (7,376 statements, 2,158 branches).
- Restored the locked Python 3.12.14 development environment after the matrix.
- Built the source distribution and wheel successfully; all 47 documentation navigation checks pass.

### Decisions

- Keep this proof separate from the execution ledger and future live campaign envelope. No notebook,
  prompt, generation request or credentials are sent by this collector; no default provider,
  prompt, static validator, fixture review or historical measurement is modified.
- Retain unknown and observed drifting identities for inspection rather than inventing defaults.
  Exact metadata fingerprints are conservative; unrelated model inventory and raw JSON whitespace
  affect record integrity but not selected-control compatibility.
- Treat samples as server advertisements, not authentication of the server, model blob bytes,
  effective runner options or hardware. Point-in-time reads do not lock the server, and hashes do
  not protect against a same-user adversary who can rewrite all evidence.

### Open questions

- Actual operator-selected metadata sampling and its binding to source/review/request identities
  still belong to the reviewed campaign envelope. The existing ledger does not consume this proof.
- Independent human review of the actual synthetic pilot is still absent. Tests, metadata agreement
  and identity compatibility do not approve that fixture or authorize notebook-level model calls.

### Next step

- Obtain the actual review and implement the offline reviewed campaign envelope/preflight before
  adding any live collection. Preserve all nine request slots, every registered attempt and explicit
  provider/execution consent and budgets; do not retroactively upgrade earlier measurements.

## 2026-10-21 - Offline notebook execution reservations and all-attempt accounting

### Completed

- Added a separate draft execution ledger for one exact source/body capture, ordered observation
  adapters, typed draft expectations/comparison policies and frozen execution budgets. Creation
  performs source/capture checks without body parsing, worker execution or model calls.
- Added exclusively published reservations before static validation or worker preparation, with
  explicit attempt IDs, UTC timestamps and manifest hashes. Completed result envelopes bind an
  existing complete pipeline artifact to that exact reservation without overwriting evidence.
- Added consent before execution I/O, frozen-capture checks, pre-publication source/reservation/setup
  rechecks and offline inspection that reconstructs static/comparison evidence. Exposed the existing
  artifact decoder for structured nested payloads without changing its format or validation.
- Retained every reservation in summaries: unfinished, statically rejected, mismatched, matched and
  typed worker failures. Interrupted callers and publication failures do not silently become
  successful outcomes or get retried under the same identifier.
- Added 62 targeted tests, including a fresh process that reserves and then exits abruptly without
  cleanup. Its reservation survives inspection and cannot be reused. Negative tests retain all typed
  failure states and reject changed setup, evidence, reservations, malformed inventories and JSON.
- Routed the actual nine-node synthetic pilot through the ledger: seventeen observable matches
  coexist with a deliberately unfinished reservation, both retained in the denominator. The original
  source notebook, CSV, hand expectations, oracle controls and pending review metadata are unchanged.
- Verified the complete Python 3.12.14 suite: 1,727 tests passed with 100% line/branch coverage
  (7,165 statements, 2,090 branches, 76 completely covered files). A subsequent 62-case ledger run
  also passed, including two boundary cases added during the complete run. Ruff, strict mypy
  (142 files) and source/wheel builds pass.
- Verified the final deterministic suites on Python 3.11.16 and 3.13.14: 1,684 passed and
  45 deselected on each, with the same 100% line/branch coverage. The real abrupt-exit test is
  integration-marked and runs in the primary suite; no live provider was called.

### Decisions

- Keep this local offline accounting separate from a reviewed live campaign collector. No model,
  cloud, secret handling, prompt, default conversion or release-threshold change is introduced.
- Reserve once and execute at most once per ID. An explicit new execution needs a new reservation;
  existing standalone execution/replay APIs are not retroactively registered or imported as attempts.
- `unfinished` means no published result, not proof of crash, timeout or termination. A running
  process and an interrupted one cannot be distinguished from stored evidence alone.
- Reuse canonical JSON, bounded reads and exclusive publication. This is not an authenticated,
  append-only log, transactional database, OS sandbox or universal power-loss durability guarantee.
  Concurrent writers and hard-crash temporary-file recovery still need operator care.

### Open questions

- The actual independent human review is still absent. Successful tests, matching outputs and
  synthetic declarations do not approve the pilot or authorize whole-notebook model calls.
- Reviewed live collection still needs verified model/server controls, campaign-wide identities,
  registered provider/execution budgets and appropriate operator isolation/privacy policies.

### Next step

- Obtain the actual independent review and add verified local model controls before designing the
  reviewed live collector. Preserve every registered attempt and all nine request slots there too.

## 2026-10-12 - Human-declared notebook review and explicit contract promotion

### Completed

- Added an offline human-review evidence API tied to an exact complete reference artifact, source
  binding and typed expectations. Reference preflight requires every planned output, matching
  comparisons and known, stable original runtime controls; none of these checks imply human approval.
- Added exclusively published pending requests with explicit author identities, no reviewer/proof,
  independence false and four unchecked worksheet sections. Decisions and completed notes are supplied
  externally, never inferred from CI, model agreement or conversion success.
- Added strict versioned declaration parsing, local non-empty proof-file hashing and drift detection,
  exact metadata/section inventories, ISO dates and full declared Git revisions. Rejected, incomplete
  and model-declared records remain inspectable without passing the promotion gate.
- Added explicit operator acceptance before promotion I/O, exact reference/source/expectation checks,
  complete independent-human declarations and reviewer/author identity separation. Published separate
  reviewed-contract wrappers without mutating draft contracts, captures or historical artifacts.
- Added 56 isolated synthetic gate tests. Positive declarations and fabricated typed transport exist
  only in temporary test roots and are not real human review, ground truth or actual pilot approval.
- Extended the actual nine-node pilot to prepare a pending request and refuse promotion despite
  seventeen matched observations. Source fixtures and their review metadata remain unchanged/pending.
- Verified the complete Python 3.12.14 suite: 1,666 passed. Deterministic Python 3.11.16 and 3.13.14
  suites each passed 1,622 tests with 44 deselected. All reached 100% line/branch coverage (6,981
  statements, 2,028 branches). Ruff, strict mypy and distribution builds pass; the locked Python 3.12
  environment is restored.
- Indexed the new workflow, updated the worksheet and next-step links, and kept the root README,
  historical model measurements, dependencies, prompts, validator and default converter unchanged.

### Decisions

- Treated reviewer identity, independence, commit provenance, evidence links and proof prose as
  externally supplied declarations. Hashes and structural checks do not authenticate any of them;
  operator acceptance must follow external verification, not a model-generated assessment.
- Kept original draft provenance/exposure history intact. No legacy gold-corpus relabeling, automatic
  source correction, human identity inference, provider call or code execution was added.
- Kept execution consent, current runtime compatibility and campaign admission separate from reading
  a review wrapper. Review inspection can occur on a different runtime; future execution cannot
  silently bypass its own compatibility/consent gates.

### Open questions

- Actual independent human review is still pending. Hosted/live workflows also need authenticated
  reviewer/operator provenance, access controls, storage/privacy policy and appropriate isolation.
- Durable execution/campaign accounting and verified model controls remain outstanding; no complete
  notebook LLM experiment or production-accuracy claim was made.

### Next step

- Obtain actual human evidence for the pilot and implement durable execution/campaign reservation,
  interruption and outcome accounting offline before any opt-in whole-notebook model collection.

## 2026-10-12 - Draft pipeline artifacts and compatible offline replay

### Completed

- Added a separate `notebook-pipeline-artifact-draft-1` API for exclusive, bounded publication of
  complete raw capture, source binding, all static slots, typed execution results, explicit draft
  expectations/policies and recomputed comparisons. Partial/error/rejected captures and failed
  workers remain visible as not evaluated; no missing output is counted as a match.
- Recorded selected local runtime identities before and after execution: Python implementation/
  version/platform/architecture, installed package metadata, lock hash and executing package-source
  hash. Missing lock/dependencies remain unknown; publication never fabricates later provenance.
- Added read-only inspection that verifies JSON integrity, current source/capture evidence and
  reconstructed static/comparison reports without executing code or contacting a provider.
- Added renewed-consent replay with exact saved budgets/observations/expectations, known compatible
  runtime controls, a frozen capture guard before execution and capture/module/request checks after
  execution. Fresh results link to their source artifact; cached observations are not reused.
- Extended the trusted nine-node pilot to publish, inspect and replay actual worker reports while
  matching seventeen observables against both notebook and hand expectations. Source fixtures,
  catalog, all six sensitivity controls, prompts, AST validation and conversion defaults are unchanged.
- Added corruption, rehashed-evidence, incomplete/reserved-only capture, provider/parse/code failure,
  exception/timeout/mismatch, runtime drift/unknown identity, consent and numeric-serialization tests.
- Verified the final complete Python 3.12.14 suite: 1,609 passed. Deterministic Python 3.11.16 and
  3.13.14 suites each passed 1,565 tests with 44 deselected. All reached 100% line/branch coverage
  (6,781 statements, 1,974 branches); Ruff, strict mypy and distribution builds pass.
- Restored the locked Python 3.12 environment. A local overlapping environment-switch attempt
  invalidated one intermediate 3.13 run; reinstalling locked dependencies and rerunning without
  concurrent environment changes produced the clean final result above, without code/lock changes.

### Decisions

- Kept the draft format separate from approved node-corpus artifacts and retained pending review.
  Explicit caller expectations and matching results are not independent business-contract approval.
- Used local installed metadata rather than importing heavy optional libraries or querying Ollama.
  Exact selected identities are compatibility controls, not binary/hardware/environment attestation.
- Publication happens after execution. A crash before publication leaves no complete runtime report;
  this increment does not claim durable execution-attempt reservation or campaign accounting.
- Preserved explicit subprocess-not-OS-sandbox, sensitive-storage and unauthenticated-hash limits.

### Open questions

- Independent human review, reviewed-contract promotion, execution/campaign accounting and verified
  live model controls remain outstanding. No whole-notebook LLM measurement or fine-tuning was run.
- Other dataset loaders, production bootstrap, broader observables and optimizer/template contracts
  remain separate roadmap work; this pilot still certifies only its locked synthetic simulation/CSV path.

### Next step

- Implement genuine reviewed-contract evidence and promotion without inventing approval, then add
  durable execution/campaign accounting and model controls before any opt-in live collection.

## 2026-10-12 - Draft complete-pipeline worker and behavioral replay

### Completed

- Added a separate consent-gated execution API for draft notebook captures. Every replay requires
  explicit consent, current source/capture verification and unchanged complete body validation.
  A single missing/error/rejected slot prevents all pipeline execution without fallback.
- Added bounded source/project byte snapshots and request hashing. Used the existing deterministic
  renderer with snapshot-backed CSV copies, required exact expected-catalog bytes and substituted
  only the statically assembled node module in a private evaluation project.
- Added a fresh Python worker that verifies snapshot bytes, checks frozen node wiring, loads the
  real CSV catalog and runs the complete Kedro DAG. Reused existing environment/process-tree/cleanup
  machinery while keeping its lack of OS-sandbox guarantees explicit.
- Added typed table, series, array, scalar and DecisionTreeClassifier-summary observations before
  dataset release. Models stay in the worker; only bounded typed JSON crosses into the parent.
- Added exact inventory/identity checks, distinct setup/business/observation/process/timeout outcomes,
  caller-supplied expectation hashes and bounded per-output comparisons. Failed runs have only
  not-evaluated checks, never partial matches or completed model scores.
- Extended the trusted complete pilot to execute and replay all nine captured bodies in fresh
  workers and compare seventeen observations against both notebook execution and hand expectations.
  Preserved pending review, all source fixtures, six sensitivity controls and historical evidence.
- Added 59 deterministic worker unit cases and three real subprocess failure cases for timeout,
  oversized results and unsupported observations. The final Python 3.12.14 suite passed 1,528 tests
  with 100% line/branch coverage (6,552 statements, 1,888 branches). Python 3.11.16 and 3.13.14 each
  passed 1,484 deterministic tests with 44 deselected and 100% coverage.
- Strict mypy passed for 136 files; Ruff lint/format and source/wheel builds passed. No dependency,
  lockfile, fixture, prompt, validator or Windows security-policy changes were made.

### Decisions

- Keep this an offline draft execution path, not a live adapter or approval mechanism. Reuse typed
  subprocess transport and value comparators without creating fake approved BehavioralCase records.
- Normalize missing table cells to JSON null while retaining dtype; explicitly exclude arbitrary
  pandas/Spark/model metadata guarantees. Observe series as one-column tables and only the existing
  pilot's limited decision-tree summary, not a parent-loaded pickle or full estimator proof.
- Treat snapshots as frozen transport bytes/private copies, not OS-immutable or race-proof files.
  Execution/comparison results are transient and runtime identity is not frozen by request hashes.

### Open questions

- Independent human review, reviewed-contract promotion and frozen runtime/model controls are still
  required before live measurement. The source notebook oracle remains trusted test-only execution.
- Complete runtime/comparison artifact publication and campaign accounting remain separate gates.

### Next step

- Bind and publish complete runtime/comparison evidence with explicit runtime compatibility controls,
  then support genuine reviewed-contract promotion before any opt-in live whole-notebook collection.

## 2026-10-12 - Durable draft notebook body evidence

### Completed

- Added a separate draft notebook capture API with a new manifest, complete source/plan/request
  binding, caller-declared provider/model/prompt identities, validator version and parsing limit.
- Reused exclusive atomic JSON publication for request reservations and exact raw outcomes or
  provider errors before proposal parsing. Rechecked current sources and complete inventory before
  every append; duplicate/unknown requests, altered evidence and publication failures stop the caller.
- Added bounded envelope reads/writes, strict JSON/schema checks and ordered missing/unfinished
  inventory. Added static replay from saved responses without provider calls, repair or fallback.
- Extended the trusted-body complete pilot test to capture all nine fixed outcomes, compare static
  replay with direct validation and execute only trusted fixture assemblies against all observations.
- Documented that inventory completeness is not static success, hashes are not authentication,
  reservation history is not a provider-call receipt, and human review remains pending.
- Added 58 offline capture unit cases. The final complete Python 3.12.14 suite passed 1,465 tests
  with 100% line/branch coverage (6,219 statements, 1,788 branches). Python 3.11.16 and 3.13.14 each
  passed 1,424 deterministic tests with 41 deselected and 100% coverage.
- Strict mypy passed for 133 files; Ruff lint and formatting passed; source/wheel builds succeeded.
  No model call, dependency/lock change, fixture correction or Windows security-policy change.

### Decisions

- Keep this increment offline and draft-only. No provider adapter, live measurement, CLI or
  untrusted-code execution is introduced; default generation and existing corpus formats stay intact.
- Require the explicit source binding on load/replay instead of constructing execution inputs from
  arbitrary persisted plans. Capture raw decoded strings losslessly, including invalid Unicode,
  before reusing the unchanged static parser/validator under the saved parsing limit.
- Treat directory inspection and source checks as point-in-time integrity checks on trusted storage,
  not cross-file locks, hostile-race protection or authenticated evidence.

### Open questions

- Independent human review and a reviewed-contract upgrade remain necessary before live evaluation.
- A future live adapter needs frozen transport/prompt/environment controls and privacy/consent gates;
  caller-declared identities alone are not enough for a reproducible live benchmark.

### Next step

- Add a dedicated consent-gated whole-pipeline worker using bounded immutable inputs and typed
  observations, then behavioral replay. Preserve separate static, runtime and review outcomes.

## 2026-10-11 - Draft notebook source binding

### Completed

- Added a separate read-only binding API for the draft whole-notebook body batch. It captures
  exact notebook, local CSV, complete contract and caller-selected expected-catalog byte identities,
  relative resolved paths and sizes, pending-review JSON, plan and ordered request inventory.
- Reused the existing loader/analyzer/deterministic planner and required exact reconstruction
  before binding the plan. Added source/catalog consistency, root containment, regular-file and
  bounded snapshot checks, plus file rechecks after reconstruction.
- Added binding integrity verification and a source-bound static batch wrapper. Changed/missing
  source files, stale reference metadata and rehashed but inconsistent cached evidence fail before
  recorded response validation. No provider call, response repair, fallback or execution follows.
- Added 80 source-binding unit cases, and routed the existing complete trusted-body pilot test
  through the binding's nine frozen requests. Notebook/CSV source fixtures, business expectations,
  provider prompts, strict body validation, default conversion and dependencies are unchanged.
- Documented partial draft-envelope validation, point-in-time filesystem checks and their limits.
  The expected catalog and business tables are byte-bound, not independently approved by this API.
- Passed the final complete Python 3.12.14 suite: 1,406 tests, 100% line/branch coverage
  (6,072 statements, 1,750 branches). Passed 1,365 deterministic tests on each of Python 3.11.16
  and 3.13.14, with 41 deselected and 100% coverage. Restored the locked Python 3.12 environment.
- Strict mypy passed for 131 files; Ruff lint/format passed for the final sources; source/wheel
  builds succeeded; `git diff --check` passed. No Windows security-policy changes were made.

### Decisions

- Accept only the current explicitly pending `pilot-draft-1` review envelope in this increment.
  Independent approval and promotion need human evidence and a separate reviewed-contract upgrade;
  a merge, passing tests or cached hash cannot manufacture them.
- Keep the source binding in memory and separate from existing unbound APIs and approved node
  corpus/artifact formats. Preserve full draft provenance rather than relabeling it as gold evidence.
- Read source files for identity, not through pandas/Spark/cloud readers. Simulation remains a
  task output without an invented file; only simulation/local-CSV declarations are supported.
- Treat hashes as content identities, not authentication. Rechecking detects observed drift but
  does not lock files across gates or provide an atomic snapshot against hostile concurrent changes.
- Keep live measurement, durable capture, immutable execution inputs and untrusted-code execution
  outside this step. The pilot's parent-process execution path is still trusted test-only code.

### Open questions

- Independent review remains pending; reviewed schema and explicit approval evidence are not yet
  supported by the draft-only binding. Other business-contract fields remain opaque hashed evidence.
- A future worker must use bounded immutable snapshots and renew execution consent, not assume
  source files stay unchanged after this point-in-time verification.

### Next step

- Add a notebook-bound durable request/raw-response evidence layer using this identity, then a
  dedicated consent-gated whole-pipeline worker and offline replay. Record human review before
  enabling approved live measurements, keeping current defaults and historical evidence intact.

## 2026-10-11 - Offline notebook body batches and trusted pilot execution

### Completed

- Added pure evaluation APIs to preflight all plan requests and validate recorded response/error
  batches without reading datasets, contacting providers, writing projects or executing code.
- Added graph checks for unresolved inputs, ambiguous producers, repeated statement provenance
  and cycles; shared import compilation/naming checks; complete parameter-evidence preflight.
- Preserved one ordered result for every planned request, exact raw text/errors, parsed bodies
  and accepted assemblies. Missing, transport, JSON, byte-limit and source-fidelity failures
  remain distinct; complete module text exists only when every node is statically accepted.
- Bound transient reports to a canonical declared-plan hash. The hash does not verify notebook
  or CSV bytes, independent review, runtime equivalence or provider authorship.
- Added 53 unit cases and six pilot cases. A fixed test-only source-echo provider accounts for
  nine calls; one failed or unrequested body leaves eight accepted nodes but no complete module.
- Executed trusted fixed assemblies in a temporary generated project using the actual CSV catalog,
  matching every notebook and hand-specified observation. No live provider, untrusted parent-process
  injection, historical corpus modification or change to the deterministic generator was introduced.
- Passed the complete Python 3.12.14 suite: 1,324 tests, 100% line/branch coverage (5,909 statements,
  1,692 branches). This collection preceded the new documentation file; the final focused run
  checks that file and all final batch/pilot/navigation cases: 110 passed.
- Passed 1,284 deterministic tests on each of Python 3.11.16 and 3.13.14, with 41 deselected and
  100% coverage. Strict mypy passed for 129 files; Ruff lint and format passed; source/wheel builds
  succeeded. Restored the locked Python 3.12 environment and passed `git diff --check`.
- Python 3.12 coverage warned that Windows application control blocked its C tracer; the Python
  tracer completed with 100% coverage. No security-policy changes, DLL unblocking or bypass occurred.

### Decisions

- Keep this first increment static and offline: no live runner/CLI, persistence schema, durable
  notebook capture, consent-gated worker, replay or approved whole-notebook benchmark score yet.
- Limit batch graphs to unique dataset producers. V1's versioned cross-task symbol rebinding
  remains supported by the default renderer but is deliberately outside this initial batch API.
- Preserve all shared imports in their original plan order, rather than selecting or reordering
  them from successful responses. Keep the existing strict body validator unchanged.
- Treat absent records as missing planned slots, not proof of collection history. Future durable
  request reservation must distinguish unmade calls from lost/interrupted evidence.
- Preserve pending human review and assistant-authored pilot provenance. Fixed source-echo tests
  show API/pipeline compatibility, not independent gold code, LLM quality or general accuracy.

### Open questions

- Independent human approval is still pending. The transient API cannot bind review evidence or
  on-disk source identities; those are required before a live notebook-bound experiment.
- Choose total capture/observation bounds and version-aware graph support in scoped follow-ups.
  The per-response UTF-8 parsing limit is not an inference, total-memory or artifact-size budget.

### Next step

- Bind exact notebook, CSV, contract, catalog and human-review identities, then add durable
  request evidence, a dedicated consent-gated whole-pipeline worker and network-free replay.
  Keep live calls gated until the complete protocol is implemented and human review recorded.

## 2026-10-11 - Pilot review and whole-notebook experiment protocol

### Completed

- Prepared an explicitly pending human review worksheet for the synthetic pilot: original
  sources, real CSV catalog, manual edge-case calculations, task coverage, splits, schemas,
  predictions and all six oracle sensitivity controls.
- Defined a human decision record requiring reviewer identity, exact revision/source hashes,
  checks, corrections and evidence. No approval or reviewer identity was fabricated.
- Proposed a body-only whole-notebook experiment with nine fixed task requests and one
  complete-pipeline outcome, preserving all failures, incomplete attempts and raw evidence.
- Documented offline acceptance for fake providers, complete validation before execution,
  real catalog loading, bounded worker observations, interruption and consent-gated replay.
- Linked both documents from the index, pilot, project status and roadmap. No fixture, schema,
  source implementation, provider prompt, dependency or historical measurement was changed.
- Passed all 50 focused documentation and pilot tests with locked Python 3.12, including
  real notebook/catalog execution and the six negative controls; `git diff --check` passed.
  The complete suite and multi-Python matrix were not rerun for this documentation-only change.

### Decisions

- Keep independent review pending until a human supplies explicit approval evidence. A merged
  pilot PR is not independent review, and the assistant cannot sign off its own expectations.
- Start with a fixed source interpretation and deterministic DAG to measure code proposals;
  LLM task discovery and an advisory structure-review role are separate experiments.
- Prepare an offline harness on clearly labeled draft inputs without live model calls.
  Approved live measurement needs recorded review, explicit consent and a separate bound envelope.
- Do not feed the pilot draft into existing approved node-corpus loaders or report isolated
  accepted nodes as successful whole notebooks. Preserve the strict faithful-conversion policy.

### Open questions

- Human reviewer, review date, corrections and evidence remain unspecified.
- Choose and test final response/observation byte limits before live measurement. The proposed
  provider/worker timeouts are protocol settings, not measurements or implemented notebook defaults.
- Select one installed local model explicitly after offline acceptance; no best-model claim,
  download, fine-tuning, paid API or second-model requirement is introduced.

### Next step

- Record human review evidence, then implement the offline notebook-bound harness and fake-provider
  regressions before any opted-in live call. Draft offline development can proceed independently.

## 2026-10-11 - Draft synthetic whole-notebook pilot

### Completed

- Added an outputless 22-cell synthetic churn notebook combining twelve seeded simulated
  clients with 21 local order rows, including conflicting duplicates, cancellations, missing
  values, a refund and an orphan customer key.
- Added a separate `pilot-draft-1` contract with source hashes, source/catalog expectations,
  nine task boundaries, hand-specified tables, split indices, predictions and segment metrics.
  Independent human review remains explicitly pending; no reviewed corpus was modified.
- Verified all 35 top-level instructions are accounted for as task source, shared imports or
  catalog loading. Static analysis neither executes the notebook nor calls the CSV reader.
- Executed the notebook in a fresh real kernel and compared a generated pipeline's registry,
  wiring, YAML configuration, real `CSVDataset` loading and observed node outputs with the
  separately specified expectations. Test-only observers preserve normal memory-dataset release.
- Added six trusted negative controls for simulation seed, duplicate selection, refund omission,
  inner joins, order-count dtype and holdout order. Five preserve aggregate accuracy `1.0` but
  fail table/schema checks; the sixth fails the original generated evaluation assertion.
- Added the CSV connector only to test dependencies. Its existing generated-project 8.x target
  requires pandas below 3, so the lockfile now resolves pandas `2.3.3` rather than `3.0.5`.
  Core dependencies, generation, validators, prompts and historical model evidence are unchanged.
- Passed the complete Python `3.12.14` suite: 1,263 tests with 100% line/branch coverage.
  Passed 1,223 deterministic tests on each of Python `3.11.16` and `3.13.14`, with 40 deselected
  and 100% coverage. The focused pilot/documentation run passed all 48 cases; all six negative
  controls were detected. Strict mypy (127 files) and Ruff lint/format passed.
- Verified the lockfile, built source/wheel distributions and restored the locked Python 3.12
  environment after the compatibility matrix. Final focused tests still pass after provenance
  clarification; fixture notebook/CSV bytes and the core runtime implementation are unchanged.
- Generated an inspectable local example under `generated/customer_churn_pilot_v1`, preserving
  the actual CSV catalog, parameters, nine node bodies and registered pipeline without model calls.

### Decisions

- Treat the notebook and expectations as assistant-authored development evidence, not independently
  approved ground truth or a whole-notebook LLM accuracy result. Do not equate a merged PR with review.
- Keep simulation output in memory without an invented catalog path. Record its seed in the
  original source; broader source descriptors and parameter extraction remain separate work.
- Check actual data identity, schemas, split alignment and intermediate outputs, not just accuracy.
  Accept a dependency-respecting schedule for independent branches rather than cell-order execution.
- Use the locked test environment and generated registry/config/catalog/runner, without claiming
  fresh-environment installation, separate `kedro run` bootstrap, cloud support or production readiness.

### Open questions

- Independent source/catalog, calculations and behavioral-contract review is still required.
- Define the opt-in whole-notebook model experiment and review-gated project integration next.
- Broader acquisition adapters, fresh-environment/CLI execution and enterprise integrations need
  their own compatibility and security acceptance gates.

### Next step

- Review the synthetic contract, then define a whole-notebook model experiment with durable raw
  evidence, full rejected denominators and explicit execution consent before testing broader inputs.

## 2026-10-11 - Categorized documentation navigation

### Completed

- Kept the root `README.md` as the GitHub/package entry point and reduced it to installation,
  quick start, concise scope/status, documentation links and contribution commands.
- Added `docs/README.md` with reading paths, status conventions and a complete categorized index.
- Moved existing documents into product, guides, reference, evaluation and experiment folders;
  kept architecture decisions under `docs/decisions` and release/development history at the root.
- Extracted the old README's overview, detailed status and V1/V2 roadmap into product documents,
  preserving original evidence, target-interface caveats and roadmap completion states.
- Updated cross-document links and added offline link/heading, index and package README checks.
- Verified preservation of all 26 moved documents and all ten extracted README sections apart
  from navigation updates. The root README is reduced from 608 lines to 111 lines.
- Passed 43 focused documentation/package tests and all 1,219 deterministic tests on Python
  `3.12.14`, with 100% line/branch coverage; 32 integration/end-to-end/external/LLM tests were
  excluded from that run. Strict mypy (126 files), Ruff lint/format and source/wheel builds passed.

### Decisions

- Group documentation by purpose, not by feature delivery date, without adding a docs framework.
- Treat compatibility as supported-scope authority, product vision as a proposal and measurements
  as corpus/runtime-specific evidence. Do not turn documentation moves into capability changes.
- Current document paths change; earlier commits/tags retain their old layout. External bookmarks
  to the old flat directory require updates. The documentation index is the current entry point.

### Open questions

- A hosted documentation site can be considered when external adoption justifies its maintenance.

### Next step

- Merge this navigation-only increment, then continue the complete synthetic notebook pilot and
  independently reviewed source/catalog and behavioral contract.

## 2026-10-11 - Multi-mode MLOps product vision

### Completed

- Recorded the broader product objective in `docs/product/product-vision.md` and linked it from the README.
- Distinguished faithful reproduction, industrialization and explicit optimization contracts.
- Documented notebook-adapted templates, automatic source/catalog interpretation, simulation,
  sklearn, Kaggle, Spark/Databricks and AWS/GCP source targets without claiming connector support.
- Recorded optional CV/Bayesian search, business KPIs, segmented metrics/plots, enterprise-selected
  MLflow/W&B tracking, privacy controls and an explicitly MDL-inspired complexity experiment.
- Defined a staged roadmap and criteria for a future separate application/platform repository.
- Verified local documentation links and the README anchor, passed all seven package tests,
  and built the source distribution and wheel. The full runtime suite was not rerun for this
  documentation-only change; pytest reported a non-failing cache-permission warning.

### Decisions

- Keep the vision in this repository for now and reuse the deterministic and evaluation core.
  Separate product modes must not weaken faithful-conversion defaults or silently alter experiments.
- Defer application/platform extraction until independent operational and release needs justify it.
  Future products should consume versioned core contracts, not duplicate notebook analysis.
- Keep this increment documentation-only: no runtime, validator, dependency or model changes.

### Open questions

- Final product packaging, local/hosted execution, business acceptance thresholds and enterprise
  profiles need validation with actual team requirements.
- A formal MDL coding scheme and independent optimization protocol remain research questions.

### Next step

- Build the complete synthetic notebook pilot and its source/catalog and behavioral contract;
  obtain independent human review before treating it as approved evaluation evidence.

## 2026-10-11 - Durable pre-execution response capture

### Completed

- Added an opt-in capture provider for full-code, corpus-bound full-code and body-only benchmarks.
  Published complete source/corpus/request/reference/scenario/configuration/provenance manifests
  before generation and an exclusive request reservation before every provider call.
- Published exact raw assistant-content strings and UTF-8 hashes, or expected provider-error
  diagnostics, before parsing, assembly, validation or execution. Failed publication aborts;
  existing captures and reserved requests are never automatically overwritten or retried.
- Added strict capture inspection, including partial evidence, missing node IDs and explicit
  separation between complete provider evidence and a completed scored benchmark.
- Added API/CLI offline recovery requiring the exact corpus, current source preflight, original
  execution bounds and renewed consent. Reused all existing generation/validation/execution paths;
  incomplete captures cannot produce completed reports and recovery makes no Ollama/metadata calls.
- Preserved existing completed artifact formats, marked recovered outputs as replay and linked their
  source identity to the canonical capture snapshot. Recovery proposal durations are zero;
  raw provenance/diagnostics are retained while runtime results are recomputed.
- Added deterministic regressions for interrupted execution, disk-write failure, duplicate requests,
  unknown outcomes, JSON/identity/hash corruption, provider errors, all CLI formats and invalid raw code.
- Passed 1,183 deterministic tests on Python `3.11.16`, `3.12.14` and `3.13.14`, with 100% line/branch
  coverage for each version. Passed all three real-worker recovery tests on Python `3.12.14`,
  covering twelve v3 scenarios per format and thirty-six executions, with no live model calls.
  Strict mypy (125 files), Ruff lint/format and source/wheel builds passed; the earlier local
  Python 3.11 DLL block did not recur in this matrix and no Windows security settings were changed.

### Decisions

- Keep capture optional and separate from scored artifacts, with no migration of historical runs.
- Reserve requests before generation so an interrupted call cannot silently become a repeated model
  request. Preserve already published outcomes, but do not claim recovery of unpublished data.
- Retain exact parameter evidence and strict validation, including complete rejected denominators.
  Do not change prompts, models, fixtures, security policies, conversion defaults or dependencies.
- Record filesystem I/O overhead and limits explicitly: hashes are not authentication, captured
  content is sensitive, and recovery scores are not live model latency or notebook accuracy.

### Open questions

- Partial captures expose existing responses but cannot finish missing requests automatically.
- Select an independently reviewed complete notebook and define observable end-to-end expectations
  before evaluating a model-assisted project conversion.

### Next step

- Merge the capture/recovery infrastructure, then start the complete-notebook pilot with separate
  source review, task-structure checks, node/pipeline generation and behavioral equivalence tests.

## 2026-10-10 - Bounded Windows worker cleanup

### Completed

- Replaced automatic worker-directory context exit with explicit cleanup shared by reviewed
  references, live proposals and offline replay execution.
- Added up to three cleanup attempts for Windows permission errors, with two 0.1-second waits.
  Persistent failures emit a logging warning containing the error and remaining directory path,
  preserving observed results and exceptions from the execution body.
- Added deterministic regressions for immediate/transient/persistent cleanup, both execution
  targets, successful values, expected exceptions, timeouts, process/result failures and original
  startup exceptions. Checked that each worker starts only once and other cleanup errors propagate.
- Documented residual-data handling and the separate, non-artifact logging channel. Raw response
  checkpointing is not implemented by this increment and unrelated interruptions can still abort
  final artifact publication.
- Passed 1,131 deterministic tests on both Python `3.12.14` and `3.13.14`, with 100% line/branch
  coverage, plus 13 real subprocess integration tests on Python `3.12.14`. Ruff lint/format,
  strict mypy (122 files) and source/wheel builds passed. No live model requests were made.
- Recorded a Python `3.11.16` startup block (`uv` error 4551), followed by an unchanged retry with
  1,128 passes and three existing runtime-test failures involving Windows-blocked pandas and
  scikit-learn DLL imports (99.92% coverage). New cleanup regressions passed; the full 3.11 suite
  is not green locally. No test exclusions, coverage threshold or security-policy changes were made.

### Decisions

- Keep this PR limited to the cleanup failure seen in the v3 experiment. Do not infer the root cause
  of the Windows lock or treat an infrastructure problem as a model rejection.
- Use standard-library temporary-directory cleanup, bounded retries and visible diagnostics rather
  than silently ignoring all cleanup errors. Do not change Windows application-control policy.
- Preserve execution/artifact schemas, validator, prompt, model/worker request counts, subprocess
  timeout and opt-in execution consent. Cleanup warnings do not alter comparison hashes or scores.

### Open questions

- Define integrity-bound, exclusive pre-execution raw-response checkpoints and their recovery
  contract without presenting partial captures as completed benchmark artifacts.
- Retain logs and inspect any remaining worker directory according to local data-retention policy.
- Confirm the full Python 3.11 suite in CI, without the local Windows application-control blocks.

### Next step

- Add durable pre-execution response capture in a separate PR, then run an independently reviewed
  complete-notebook pilot rather than extrapolating node-corpus scores to arbitrary notebooks.

## 2026-10-10 - Same-runtime fresh v3 format measurements

### Completed

- Froze unchanged v3 source/corpus/dependency-lock identities, revision `39d2127`, Python `3.12.14`,
  Ollama `0.40.2`, model digests and a partially balanced full/body order before the complete series.
- Retained an initial incomplete Windows-temp cleanup attempt with no published artifact or
  recoverable raw-response archive, rather than presenting it as a model rejection or successful run.
- Recorded a separate replacement protocol with process-local workspace temp storage and exact
  response capture before validation/execution. Twelve reference scenarios passed first; no
  application source, dependency, fixture, prompt, validator or security policy was changed.
- Completed all twelve scheduled live runs: general-model full/body and code-model body each
  accepted 4/4 nodes and matched 12/12 scenarios; code-model full code retained 3/4 and 9/12.
- Inspected the code model's repeated partition assertion omission, rejected before execution;
  kept all three unevaluated scenarios in each denominator and applied no repair or proposal retry.
- Captured 48 exact assistant responses and 24 before/after runtime snapshots, including empty
  initial residency, observed 4096-token contexts and full VRAM residency for each selected model.
- Replayed all twelve complete artifacts with provider/metadata network guards. Raw/parsed code,
  rejection diagnostics, non-timing summaries and worker/comparison evidence agree with sources.
- Produced six live and six replay format comparisons plus three body-only model comparisons.
  Code-model body gains one node and three scenarios in each format pair; general-model format
  outcomes and between-model body outcomes are unchanged, with zero regressions.
- Verified byte-identical raw responses within each model/format across three complete runs.
  Published all 24 canonical artifact identities, 36 rounded durations and protocol/audit identities;
  raw evidence and one-off local runners remain in ignored `generated/`.
- Passed 1,113 deterministic tests on Python `3.12.14` with 100% line/branch coverage after an
  unchanged rerun of a Windows-blocked NumPy import. Ruff lint/format and both distribution builds
  passed. Documentation hashes, rounded durations and links were checked against the archives.
  The full multi-version suite was not rerun for this documentation-only increment;
  mypy's module entry point was blocked
  twice by application-control rejection of a native `internal` DLL, not a type-check finding.

### Decisions

- Treat complete v3 results as observations on four explicit task contracts, not arbitrary
  notebooks, new deterministic conversion support or isolated causal assembly effects.
- Keep both body-only models as pilot candidates; the specialized model is not universally
  better and no provider/default is promoted. Earlier v2 parameter failures remain separate.
- Preserve the incomplete attempt and changed temp-root/observer protocol explicitly; no cold
  run, rejected proposal or slow duration is hidden, and preliminary v3 exposure is acknowledged.
- Preserve measured fixtures. Any tuning informed by these results makes v3 development evidence
  and requires another held-out dataset for subsequent claims.

### Open questions

- What durable checkpoint and cleanup-error behavior should the distributed benchmark guarantee
  on Windows, where cleanup can otherwise prevent publication of an entire run?
- Will the candidates preserve structure and behavior on independently reviewed full notebooks?
- Can local application-control DLL restrictions be resolved through the user's approved system
  configuration without weakening execution or validation safeguards?

### Next step

- Harden worker cleanup and pre-execution response capture, then evaluate reviewed complete
  notebooks for grouping, interfaces, pipeline wiring, source traceability and project equivalence.
  Training, broad deployment and promotion remain premature on these four tasks.

## 2026-10-09 - Corpus-bound full-code and body-only comparison

### Completed

- Added an opt-in full-code envelope capturing the complete typed corpus before provider calls,
  with the same canonical identity as body benchmarking and a separate outer artifact hash.
- Added strict dictionary/file loading, duplicate-key rejection, raw/code revalidation, exact
  source/request/scenario bindings, executed-response identity and recorded-result recomparison.
- Preserved full-code/provider-error/invalid-response/invalid-code evidence without repair,
  execution of rejected proposals or retroactive binding of historical artifacts.
- Added consent-gated bound replay with exact corpus identity and raw responses, offline operation,
  renewed validation and the whole source envelope hash.
- Added dedicated cross-format comparison API/CLI with identical model/configuration/runtime
  controls, summary count/rate/duration consistency and every scenario in the change table,
  including scenarios never evaluated on either side.
- Required known matching repository revision, Ollama version and model digest for two live
  artifacts; comparisons involving replay are explicitly outcomes-only with null proposal-time deltas.
- Tested failure paths and offline CLI orchestration; executed both authored reference formats
  and full-code replay on all twelve v3 scenarios in real subprocesses without model calls.
- Documented commands, trust boundaries, missing experimental controls and the next measurement
  gate. Kept existing artifacts/comparators, corpus files, prompts, validator and defaults unchanged.
- Passed 1,142 full-suite tests on Python `3.12.14` and 1,113 deterministic tests on each of
  `3.11.16` and `3.13.14`, all with 100% line/branch coverage (5,502 statements, 1,568 branches).
  Initial Windows runs encountered a pandas DLL rejection and a stalled legacy import;
  unchanged reruns passed without changing application-control policy.
- Passed Ruff lint/format, strict mypy through its Python module entry point and both distribution
  builds. Restored the locked development environment to Python `3.12.14`.

### Decisions

- Capture fresh evidence before generation instead of assigning current corpus hashes to old files.
- Compare both format paths and their respective prompts, not claim an isolated assembly effect.
- Treat matching recorded controls as necessary, not proof of identical load, model residency,
  dependency state, seeds/context or an authenticated clean worktree.
- Preserve rejected proposals and all scenario denominators rather than select passing nodes.

### Open questions

- Will the body-only candidate remain faithful on immutable v3 under contemporaneous controls?
- Which real-world notebooks should follow for planning and full-project equivalence?

### Next step

- Review and merge this comparison increment, then measure both local models repeatedly on v3
  with unchanged prompts, same-runtime full-code/body-only controls, raw archives and offline replay.
  No scored v3 evaluation or provider promotion has been performed in this increment.

## 2026-10-07 - Fresh standalone node corpus v3

### Completed

- Added four disjoint task notebooks and independent hand-authored node contracts in `v3`, with
  twelve scenarios, four expected exceptions, eighteen output records and eight invalid variants.
- Covered a stdlib helper/list comprehension, Unicode case folding, inclusive conditional
  partitioning, stateful transactions with `continue`/raise and multi-output tied table ranking.
- Kept `v1`/`v2` measured fixtures, schemas, prompts, production code and validator unchanged.
- Pinned full corpus identity and tested source provenance, notebook validity, empty execution
  state, ordered interfaces, body/reference AST assembly and disjoint prior identities/sources.
- Detected every fixed negative control statically and through the intended behavioral scenario.
- Executed all twelve references and validated proposals in real subprocesses, then benchmarked
  reference bodies and replayed their raw responses offline; no Ollama model was invoked.
- Documented fixture eligibility versus independent human sign-off: maintainer PR review is
  required before first scored evaluation. These candidates are synthetic task snippets, not
  complete notebooks or a new model-accuracy claim.
- Passed 1,071 full-suite tests on Python `3.12.14` and 1,043 deterministic tests on each of
  `3.11.16` and `3.13.14`, all with 100% line/branch coverage. Ruff lint/format and strict mypy
  passed; the Windows mypy launcher was blocked, so its Python module entry point was used
  without modifying application-control policy.
- Built both distributions, verified the pinned corpus identity and documentation links, and
  restored the locked development environment to Python `3.12.14`.

### Decisions

- Keep this dataset separate rather than mixing the fresh cases into the tuned development corpus.
- Freeze candidate identity before model observation; preserve future measured revisions.
- Use only existing supported scopes. Nested helpers remain rejected rather than weakening
  validation to admit them. Imported stdlib helpers exercise the existing allowed-import boundary.

### Open questions

- How will both local models perform on these new cases without prompt changes?
- Which independently reviewed real notebooks and additional supported task patterns should follow?

### Next step

- Review and merge the candidate dataset, then add corpus-bound cross-format comparison and
  same-runtime controls before scored evaluation. Full notebook and project equivalence remain.

## 2026-10-06 - Repeated local body-only model measurements

### Completed

- Recorded three live `qwen3:8b` runs followed by three `qwen2.5-coder:7b` runs on the unchanged
  eight-node, seventeen-scenario `v2` development corpus at revision `f334359`.
- Captured Ollama `0.35.1`, Python `3.12.14`, full model digests, exact corpus identity and
  unchanged `node-body-v1` prompt / `node-code-validation-v4` validation with parameter evidence.
- Observed stable 7/8 accepted nodes and 16/17 matches for the general model, and 8/8 and 17/17
  for the code model, with no provider errors, invalid responses, mismatches or execution errors.
- Inspected the general model's imputation rejection: a retained literal instead of the exact
  planned parameter argument. No retry, output repair or validator exception was applied.
- Replayed all six artifacts offline; verified raw/parsed/assembled responses, non-timing
  summaries and per-scenario comparisons against their live source envelopes.
- Created thirteen body comparisons: stable intra-model and live/replay outcomes, plus one improved
  node/scenario for the code model in each paired cross-model comparison with zero regressions.
- Confirmed byte-identical raw responses within each model across three runs. Retained every
  duration, whole artifact hash and the rejected scenario's full denominator in the report.
- Checked historical requests/source identities/configuration and unchanged corpus, lockfile and
  validator content; documented the historical Ollama `0.35.0` versus current `0.35.1` caveat.
- Kept raw artifacts private in ignored `generated/`; changed documentation only.
- Passed 1,038 deterministic tests on Python `3.12.14` with 100% line/branch coverage, Ruff
  lint/format, strict mypy and distribution builds. The full multi-version test suite was not
  rerun for this documentation-only change.
- Verified every published model/corpus/artifact hash, all eighteen rounded durations and local
  report links directly against the recorded evidence.

### Decisions

- Prefer the code model plus body-only assembly for further evaluation, not as a new default.
- Treat these previously inspected synthetic tasks as development regressions, not fresh held-out
  evidence, whole-notebook accuracy or a causal format ablation.
- Keep runtime validation strict and make no silent repairs or project-generation integration.

### Open questions

- Will the candidate remain faithful on fresh task patterns and independently reviewed notebooks?
- Will contemporaneous full-code controls reproduce the historical format differences?

### Next step

- Add independent tasks and a corpus-bound full-code/body-only bridge with same-runtime controls
  before broader accuracy claims or promotion. Full notebook and structure-planner evaluation remain.

## 2026-10-06 - Body-only benchmark CLI and compatible comparison

### Completed

- Added explicit `--proposal-format node-body` selection to behavioral benchmark run/replay/compare.
- Kept full-code CLI defaults, artifact formats, prompts, validation and conversion unchanged.
- Made exact parameter evidence mandatory in body runs and retained renewed execution consent.
- Added a body comparison API with envelope revalidation, corpus/source identity, compatible
  validation/execution contracts, outer artifact hashes, full summaries and rejection diagnostics.
- Recorded both model/prompt/environment/configuration metadata; replay provider timing is
  non-comparable to live timing and its delta is null.
- Added offline CLI orchestration, real artifact roundtrips, format isolation, consent, exclusive
  output and compatibility regression tests without model calls.
- Passed 1,056 tests on Python `3.12.14` and 1,038 deterministic tests on each of `3.11.16` and
  `3.13.14`, all with 100% line and branch coverage (5,279 statements and 1,504 branches).
- Passed Ruff lint/format, strict mypy and distribution builds.

### Decisions

- Require explicit artifact format instead of inferring it from untrusted files.
- Compare only body artifacts in this increment. Legacy full-code artifacts lack complete corpus
  identity; case-name equality is insufficient for safe automated cross-format conclusions.
- Keep metrics over all proposals/scenarios, including rejected and not-evaluated outcomes.

### Open questions

- Will body-only prompting improve acceptance and behavioral match rates for either local model?
- What corpus-bound evidence should accompany historical full-code runs for cross-format comparison?

### Next step

- Measure both local models on the unchanged eight-node, seventeen-scenario corpus, archive raw
  bodies, replay offline and compare repeated runs; no body-only accuracy improvement is claimed yet.

## 2026-10-04 - Body-only benchmark artifacts and offline replay

### Completed

- Added `run_node_body_benchmark` and an explicit body-only artifact envelope, schema `1.0`.
- Reused behavioral metric serialization and factored the existing accepted-proposal evaluation
  helper without changing full-code reports, artifacts, prompts or conversion defaults.
- Preserved exact raw responses and parsed bodies, including static rejections, while exposing
  assembled code and evaluations only for accepted proposals.
- Recorded body, assembly, evidence, prompt and validator versions with source and corpus identities.
- Added duplicate-key rejection, raw/parsed/assembled consistency checks, mutation detection and
  exclusive atomic writes using existing artifact helpers.
- Added replay without provider/network calls, requiring supported versions, the exact corpus,
  matching recorded sources and renewed execution consent. Replay proposal durations are zero.
- Executed and replayed all seventeen scenarios for the eight approved reference nodes in real
  subprocesses. These are compatibility results, not new model-accuracy measurements.
- Passed 1,036 tests on Python `3.12.14` and 1,018 deterministic tests on each of `3.11.16` and
  `3.13.14`, all with 100% line and branch coverage. The previously observed Windows pandas DLL
  failure did not recur on this Python 3.11 run; no security policy or tests were changed to bypass it.
- Passed Ruff lint/format checks, strict mypy and distribution builds; restored the locked
  development environment to Python `3.12.14`.

### Decisions

- Keep body-only artifacts explicitly separate from full-code artifacts; do not silently relabel
  raw body responses as complete model-generated functions.
- Bind replay to all reviewed corpus content, not only successful scenario IDs or node names.
- Preserve rejected proposals without synthesizing repair code or dropping their denominators.
- Scope this PR to the Python API and artifact/replay boundary, with no live model calls or CLI changes.

### Open questions

- How should comparisons label the structural change from full-code proposals to deterministic assembly?
- Will body-only prompting improve the measured acceptance of the two local models?

### Next step

- Add explicit body-only CLI run/replay and compatible artifact comparison, then capture controlled
  local measurements for both models on the unchanged eight-node, seventeen-scenario corpus.

## 2026-10-04 - Opt-in Ollama body-only provider and service

### Completed

- Added a separate local `OllamaNodeBodyProvider` using the existing bounded chat transport.
- Added prompt `node-body-v1`, always supplying exact parameter evidence and preserving raw
  source as untrusted JSON data without function-shell examples.
- Added provider-neutral `NodeBodyProvider`, `request_node_body` and immutable `NodeBodyResult`.
- Retained exact raw assistant JSON, parsed body, assembled full-code response and application-owned
  provider, model, prompt and assembly versions for accepted proposals.
- Added simulated transport checks for all eight reviewed reference bodies, schema separation,
  lazy construction, error boundaries, preflight failures and absence of execution.
- Pinned the new prompt digest without changing the existing full-code prompt digests.
- Passed 990 tests on Python `3.12.14` and 973 deterministic tests on `3.13.14`, both with 100%
  line and branch coverage, plus Ruff, mypy and distribution builds.
- On Python `3.11.16`, 969 deterministic tests passed, including every new test. The same four
  existing worker tests failed because Windows application control blocked pandas' `indexing`
  DLL; the Linux CI check remains required. No tests or coverage requirements were weakened.

### Decisions

- Keep this integration opt-in through the Python API, with no CLI/default changes or live calls.
- Require exact parameter evidence before provider I/O; do not provide a weaker body-only mode.
- Preserve strict validation, execution consent and the prohibition on automatic proposal writing.
- Build this branch on the body-contract branch while its merge into `main` remains pending.

### Open questions

- Does this body-only mode improve model acceptance without cross-task regressions?
- How should benchmark artifacts retain both raw body and assembled response for rejected cases?

### Next step

- Add a versioned body-only benchmark/replay adapter and then measure both local models on the
  unchanged corpus, with explicit behavioral-execution consent and complete provenance.

## 2026-10-04 - Body-only contract and deterministic function assembly

### Completed

- Added immutable `NodeBodyResponse` schema `1.0`, with exact JSON fields and separate schema export.
- Added `assemble_node_body` and version `node-body-assembly-v1`, producing a compatible
  `NodeCodeResponse` from the trusted request interface and an untrusted body.
- Selected only referenced allowed imports in request order and appended the exact output return.
- Used AST assembly to preserve multiline string values without textual-indentation changes.
- Added offline fidelity, identity, import, parameter and non-execution regressions, plus checks
  against eight reviewed reference bodies and seventeen consent-gated behavioral scenarios.
- Passed 952 tests on Python `3.12.14` and 935 deterministic tests on `3.13.14`, both with
  100% line and branch coverage, plus Ruff, mypy and distribution builds.
- On Python `3.11.16`, 931 deterministic tests passed, including all new body tests; four existing
  worker tests failed because Windows application control blocked pandas' `indexing` DLL.
  A retry reproduced the environment failure; the Linux CI check remains required.

### Decisions

- Keep the existing full-code provider mode, prompts and validator unchanged.
- Do not repair bodies, insert missing statements, strip unwanted statements or substitute literals.
- Treat reference compatibility separately from model accuracy. No live model was called this step.
- Preserve execution consent and keep accepted proposals out of automatic project generation.

### Open questions

- Will a body-only local prompt improve end-to-end acceptance without cross-task regressions?
- Which fresh independent tasks should be added before assessing generalization?

### Next step

- Add an explicit local body-only provider and prompt, then a versioned benchmark/replay adapter
  recording raw bodies, assembled responses and assembly provenance before comparing both models.

## 2026-10-03 - Statement-retention prompt rejected after cross-task regressions

### Completed

- Tested generic source-statement retention instructions and assembly examples without changing
  source requests, parameter derivation, schemas, corpus references or validator policy.
- Archived the complete `node-code-v5` candidate at clean revision
  `f5252ce230f92137328f1058d8fbe934d418c9e6` before capturing one live run per local model.
- Evaluated the same eight nodes and seventeen scenarios with the existing model digests,
  Ollama `0.35.0`, Python `3.12.14` and validator `node-code-validation-v4`.
- Observed 6/8 accepted nodes and 13/17 matches for `qwen3:8b`, versus 6/8 and 15/17 on `v4`.
  The code model accepted 3/8 and matched 6/17, versus 7/8 and 16/17 on `v4`.
- Confirmed the metric node retains its final expression and matches its reviewed scenario on
  both models, but other proposals add source-absent expressions, lose parameter arguments or
  put imports outside the requested function structure.
- Compared each candidate with its `v4` baseline and replayed both offline. Replays reproduced
  the same statuses; the validator blocked every rejected proposal before execution.
- Restored production code exactly to `main`: active prompts remain default `v1` and opt-in `v4`.
- Added pinned fixture digests for both active prompts and six source-data regression cases for
  standalone expressions, calls and assertions without invoking a provider.
- Passed 886 tests on Python `3.12.14` and 870 deterministic tests on each of Python `3.11.16` and
  `3.13.14`, all with 100% line and branch coverage, plus Ruff, mypy and distribution builds.

### Decisions

- Do not promote a prompt based on one corrected task when other reviewed tasks regress.
- Preserve the archived candidate revision and private raw artifacts, but keep only aggregate
  reviewable evidence in documentation. Uncommitted exploratory drafts are not reproducible baselines.
- Stop the candidate experiment after observed regressions rather than claim three-run stability.
- Treat the inspected corpus as development regressions for later prompt work; new generalization
  measurements require fresh independently reviewed cases.
- Keep strict validation and avoid silent repair or execution of rejected code.

### Open questions

- Can a deterministic function shell eliminate structural failures while leaving useful source-body
  reasoning to the model under an explicit contract?
- What fresh task families and complete notebooks should validate that approach?

### Next step

- Specify and test a versioned source-body proposal contract with deterministic signature, import
  boundaries and terminal-return assembly, retaining validation and explicit execution consent.

## 2026-10-02 - Local code model improves split fidelity without validator changes

### Completed

- Installed `qwen2.5-coder:7b` locally in Ollama, verifying Q4_K_M model digest
  `dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364`.
- Captured three live candidate artifacts at revision `0a259927d0db954fdadb4b9d4d1b18afc29543f3`
  using Ollama `0.35.0`, Python `3.12.14`, prompt `node-code-v4` and validator
  `node-code-validation-v4`, then replayed the first artifact without model calls.
- Reproduced 7/8 accepted nodes and 16/17 end-to-end scenario matches in all three runs and replay,
  compared with 6/8 accepted nodes and 15/17 matches for the unchanged `qwen3:8b` baseline.
- Verified identical source hashes, request objects, prompt/validator versions and configuration
  between models; the measured repository revisions differ only in documentation.
- Confirmed the split node keeps its import at module level and matches the reviewed output arrays.
  The metric node still omits the final standalone `mae` expression and is rejected before execution.
- Compared every live candidate with baseline run 1 and compared candidate run 1 with later runs
  and replay. Cross-model comparisons each found one improved proposal and scenario, with no
  proposal or evaluated-scenario regressions. All eight candidate raw responses were byte-identical.
- Documented the protocol, artifact identities, per-task outcomes and all timings, retaining raw
  artifacts in ignored `generated/` rather than publishing notebook source and model responses.
- Passed all 880 tests on Python `3.12.14` with 100% line and branch coverage, Ruff checks, mypy and
  distribution builds. Production code, prompt, validator, corpus and defaults remain unchanged.

### Decisions

- Treat the code-specialized model as a candidate for the next pilot, not a general accuracy claim.
- Keep strict static rejection and separate it from runtime mismatches; the rejected metric
  proposal's behavioral equivalence remains unmeasured.
- Do not infer a speed advantage from the variable live timings or compare replay model latency.
- Retain the deterministic conversion default and explicit opt-in model selection.

### Open questions

- Can a general statement-retention instruction resolve the remaining rejection for both models?
- How does the candidate perform on fresh task families and complete notebooks?

### Next step

- Introduce a versioned prompt clarification without relaxing validation, using the current corpus
  as development regressions and fresh independent cases for later generalization measurements.

## 2026-10-02 - Expanded qwen3 baseline passes the four new tasks

### Completed

- Captured three live artifacts on dataset `v2` at repository revision
  `4aaf9da417e444aac9dcbe274f274d865e46e357`, using the unchanged `qwen3:8b` model digest,
  Ollama `0.35.0`, Python `3.12.14`, prompt `node-code-v4` and validator `node-code-validation-v4`.
- Reproduced 6/8 statically accepted nodes and 15/17 end-to-end scenario matches in all three runs.
- Verified all twelve scenarios linked to aggregation, joins, categorical encoding and date features,
  including their expected exceptions, with no behavioral mismatch or execution error.
- Confirmed the original two rejection causes: an omitted standalone `mae` expression and a
  duplicated function-local import in the split node. Their two scenarios were not executed.
- Replayed the first artifact offline with the same outcomes and compared it with both later runs
  and the replay; all proposal statuses and evaluated scenario statuses remained unchanged.
- Confirmed byte-identical raw responses for seven tasks and identical function code for all eight;
  the split node varied only by one word in its review note.
- Documented per-task results, provider/execution durations, configuration and artifact identities.
- Passed all 880 tests on Python `3.12.14` with 100% line and branch coverage, plus Ruff lint and
  formatting checks, mypy and distribution builds. No production code or test fixtures changed.

### Decisions

- Preserve the existing prompt, validator and reviewed corpus during this measurement.
- Treat 88.24% on `v2` as a dataset-specific observation, not an improvement over 60% on `v1`:
  the original subset still matches only three of five scenarios.
- Keep raw artifacts private in ignored `generated/`; commit only aggregate, reviewable evidence.
- Distinguish strict static-contract failures from observed behavioral mismatches; rejected proposals
  were not executed and their semantic equivalence remains unmeasured.

### Open questions

- Determine whether another lightweight local code model meets the unchanged fidelity contract.
- Extend evaluation beyond synthetic task cells to representative complete notebooks.

### Next step

- Compare a second local code model on the same eight nodes and seventeen scenarios, retaining the
  same prompt and validator before considering prompt tuning or fine-tuning.

## 2026-10-02 - Independent evaluation expands to eight tasks

### Completed

- Added dataset revision `v2` with eight node references, seventeen behavioral scenarios and
  seventeen invalid code examples, preserving all measured `v1` contracts.
- Added source notebooks for sorted aggregation, validated customer joins, categorical indicators
  and strict date parsing with calendar features.
- Added nominal, boundary and exception scenarios for each new task, including refunds and missing
  amounts, unmatched keys and duplicate customer keys, missing categories, leap days and empty input.
- Verified source hashes, static reference acceptance and rejection of all invalid proposals.
- Executed all seventeen reference scenarios and reviewed proposals successfully, and verified that
  eight semantic negative controls produce behavioral mismatches.
- Verified that the benchmark requests each of the eight nodes once and evaluates all seventeen
  linked scenarios with an offline reference provider.

### Decisions

- Publish an expanded dataset directory while keeping the case schemas at `1.0` and freezing `v1`.
- Author references and expected outputs independently from the V1 generator and model responses.
- Keep string and integer output dtypes explicit, including aggregation keys across pandas versions.
- Keep date values within the existing JSON transport by using date-string inputs and calendar
  string/integer outputs.

### Open questions

- Measure how the current local model generalizes to the new tasks.
- Add complete real-world notebooks and further task families beyond the synthetic task cells.

### Next step

- Run the unchanged `qwen3:8b` prompt and validator on dataset `v2`, then compare another local code
  model on exactly the same evidence before tuning the prompt.

## 2026-10-02 - Repeated qwen3 baseline confirms stable failure modes

### Completed

- Captured three independent live `qwen3:8b` artifacts with Ollama `0.35.0` and complete model,
  runtime and repository provenance.
- Replayed the first artifact offline through the current parser, validator and behavioral worker.
- Compared run 1 against runs 2 and 3 and against its replay.
- Reproduced 2/4 statically accepted nodes and 3/5 end-to-end scenario matches in every live run and
  in replay, with no proposal or scenario regression.
- Confirmed byte-identical raw responses for three tasks; the fourth changed only one explanatory
  word while preserving the same rejected function.

### Decisions

- Do not commit raw artifacts because they contain source and model output; keep only aggregate,
  reviewable measurements in project documentation.
- Treat the first-run provider duration as warm-up affected and retain all three durations rather
  than reporting only the fastest run.
- Classify both failures as systematic prompt/model behavior: one omitted standalone expression and
  one duplicated import inside the function.

### Open questions

- Determine whether these failure modes persist on a broader corpus and another lightweight local
  code model.
- Define representative notebook categories and review criteria for the next held-out cases.

### Next step

- Expand the independent corpus before modifying the prompt, then compare the unchanged baseline
  against at least one other local model on the same reviewed evidence.

## 2026-10-02 - Behavioral benchmarks become replayable evidence

### Completed

- Added artifact schema `1.0` around complete behavioral benchmark reports, including raw model
  responses, canonical report hashes, execution configuration and environment provenance.
- Added atomic exclusive JSON publication so benchmark evidence is never partially written or
  silently replaced.
- Added offline replay through the current parser, static validator and behavioral worker without
  contacting Ollama.
- Added artifact comparison for acceptance, per-node and per-scenario changes, end-to-end behavior,
  execution duration and comparable live-provider latency.
- Added `behavioral-benchmark run`, `replay` and `compare` CLI workflows with deterministic tests.

### Decisions

- Keep the existing benchmark report schema unchanged and place reproducibility metadata in a
  separate versioned envelope.
- Preserve every raw response as the replay input; parsed output alone is insufficient to audit a
  future parser or validator change.
- Set replay provider duration to zero and refuse to present it as comparable live-model latency.
- Continue requiring explicit untrusted-code execution consent for both live runs and replay.

### Open questions

- Define the first larger representative notebook corpus and its review process.
- Decide which prompt and local-model variants should be measured repeatedly before setting a V2
  release threshold.

### Next step

- Capture repeated live artifacts for baseline prompt/model variants, compare their failure modes,
  then expand the held-out corpus before tuning prompts against the current five scenarios.

## 2026-09-28 - Real provider outputs receive end-to-end behavioral metrics

### Completed

- Added behavioral code benchmark schema `1.0` over four independent nodes and five scenarios.
- Added complete corpus preflight before provider I/O and one provider call per shared node.
- Added explicit static acceptance, evaluated-match and end-to-end scenario denominators.
- Kept provider, parsing, static-validation, mismatch and execution failures separate.
- Ran local `qwen3:8b` with prompt `node-code-v4`: 2/4 nodes accepted and 3/5 scenarios matched
  end to end, with no mismatch or runtime failure among accepted proposals.

### Decisions

- Use end-to-end scenario match rate as the primary model-development measure so rejected nodes are
  not hidden by a conditional success rate.
- Reuse one accepted proposal for every reviewed scenario linked to that node.
- Keep real Ollama calls outside default CI and require explicit untrusted-code execution consent.
- Treat the initial 60% result as one small development observation, not an accuracy guarantee.

### Open questions

- Determine whether prompt changes can fix omitted standalone expressions and function-local imports
  without regressing parameter fidelity.
- Expand the independent corpus before selecting a default local model or release threshold.

### Next step

- Preserve raw real-model benchmark reports and compare prompt/model variants on identical evidence,
  then expand the held-out corpus with representative notebooks and reviewed behavioral scenarios.

## 2026-09-28 - Validated proposal execution connected to behavioral comparison

### Completed

- Added `execute_behavioral_proposal` on the same bounded subprocess path as approved references.
- Required request-specific static validation before any proposal process can start.
- Added explicit `allow_untrusted_code_execution=True` consent because the worker is not an OS
  sandbox.
- Added proposal-evaluation report schema `1.0`, combining execution, comparison and the exact
  response SHA-256.
- Passed the four reviewed responses through the proposal path across all five behavioral scenarios.

### Decisions

- Reuse one worker protocol for references and proposals to prevent security and behavior drift.
- Materialize inputs inside every fresh worker so reference and proposal runs never share mutable
  runtime values.
- Keep proposal execution outside automatic generation and require explicit caller authorization.
- Do not claim model accuracy from reviewed reference responses routed through the proposal API.

### Open questions

- Choose a container or OS sandbox before positioning proposal execution for untrusted production
  workloads.
- Decide which local Ollama models and prompts should form the first measured behavioral benchmark.

### Next step

- Run real local-provider proposals against the reviewed cases and add aggregate behavioral,
  latency and failure metrics without weakening deterministic fallback behavior.

## 2026-09-28 - Deterministic behavioral comparison reports implemented

### Completed

- Added comparison report schema `1.0` with distinct matched, mismatch and execution-error states.
- Implemented type-sensitive exact comparison, tolerant numeric comparison, structural array
  comparison and policy-driven table comparison.
- Added exact exception-type and stable message-fragment matching with actionable diagnostics.
- Added deterministic corpus aggregation and canonical dictionary and JSON serialization.
- Compared all five approved reference scenarios successfully, including the expected exception.

### Decisions

- Keep shape and value order structural for arrays; make dtype checking explicit.
- Keep table row order structural while allowing explicit column-order, dtype and index policies.
- Treat worker and serialization failures separately from completed behavioral mismatches.
- Interpret the current `5/5` result as harness validation, not generated-code or model accuracy.

### Open questions

- Choose the isolation boundary required before executing model-proposed functions.
- Decide whether non-finite arrays/tables and richer data types require a behavioral schema update.

### Next step

- Define and implement the isolated proposal-execution boundary, using independently materialized
  inputs before comparing generated code with the approved reference expectations.

## 2026-09-28 - Approved behavioral references execute in isolated workers

### Completed

- Added execution result schema `1.0` for typed outputs, raised exceptions, bounded captures,
  duration and explicit setup, timeout, process and serialization failures.
- Added a fresh-interpreter worker for approved reference functions with `-I`, static revalidation,
  temporary working directories, filtered environments and bounded request/result transport.
- Added configurable deadlines, new process groups and process-tree termination on timeout.
- Executed all five reviewed behavioral scenarios across the independent node-code corpus,
  including the expected missing-column exception.

### Decisions

- Execute only source-controlled, human-approved references in this milestone; model proposals
  remain non-executable until their isolation policy is explicit.
- Treat process separation as fault containment, not an OS sandbox: filesystem and network access,
  plus portable CPU and memory limits, remain unresolved.
- Reuse the tagged behavioral values for subprocess transport and continue to reject pickle,
  arbitrary objects and non-finite runtime outputs.

### Open questions

- Choose the isolation boundary required before executing model-proposed functions.
- Decide whether non-finite arrays/tables and richer data types require a behavioral schema update.

### Next step

- Implement deterministic exact, numeric, array and table comparators for approved reference
  results before enabling execution of any model proposal.

## 2026-09-27 - Behavioral comparison evidence contract defined

### Completed

- Added schema `1.0` for reviewed runtime inputs, outputs, expected exceptions and comparator rules.
- Added immutable tagged values for finite scalars, nested lists/objects, typed arrays and tables.
- Added exact, numeric, array and table comparison specifications with explicit tolerance, dtype,
  ordering and index policies.
- Added five scenarios linked to the independent node-code corpus: four successful workflows and
  one expected missing-column exception.
- Added strict deterministic serialization, duplicate-key and non-finite-value rejection, corpus
  loading, and interface validation against node arguments and outputs.

### Decisions

- Do not use pickle or accept arbitrary Python objects as behavioral evidence.
- Keep comparison intent separate from execution; this milestone imports and runs no proposed code.
- Require array and table outputs to select dedicated comparators so shape, dtype and ordering
  policies stay explicit during review.
- Permit multiple behavioral scenarios for one node-code case, including expected exceptions.

### Open questions

- Define process isolation and resource controls that work consistently on supported platforms.
- Decide how future schemas represent fitted models, sparse data, timestamps and extension dtypes.

### Next step

- Implement a subprocess worker for reviewed reference functions with timeout, temporary-directory,
  environment and output-size controls before comparing any model proposal.

## 2026-09-27 - Independent node-code evaluation corpus established

### Completed

- Added a strict versioned schema and deterministic loader for reviewed node-code cases.
- Added four held-out task notebooks covering custom feature engineering, regression evaluation,
  mixed-type imputation and a two-parameter holdout split.
- Authored four reference functions independently of the planner and V1 generator, plus nine
  reviewed invalid proposals covering omissions, changed operations, malformed syntax, missing or
  local imports, ignored parameters, nested mappings and swapped arguments.
- Added SHA-256 and exact-code-cell provenance checks for every case.
- Added separate compilation, static validation, reference AST, expected-diagnostic, detected-error
  and false-rejection metrics. All four references pass and all nine invalid examples are detected.

### Decisions

- Keep this corpus provider-free: it evaluates stored reviewed responses and makes no Ollama call.
- Require explicit approval and at least one invalid example per case.
- Keep source provenance independent from planning and generation so implementation output cannot
  silently become its own ground truth.
- Treat the initial corpus as a validator regression baseline, not representative model accuracy.

### Open questions

- Select rights-cleared real-world notebooks to expand beyond small synthetic tasks.
- Define serializable runtime inputs and output comparators for isolated behavioral evaluation.

### Next step

- Specify and implement an isolated behavioral-comparison contract before executing any proposed
  node code or integrating it into generated projects.

## 2026-09-27 - Source fidelity checked for all proposed node bodies

### Completed

- Extended the existing source-derived AST check to parameter-free tasks in validator v4.
- Added regressions for deleted, added, reordered and modified instructions, including standalone
  expressions, nested operations, docstrings and assignments preceding unchanged assertions.
- Kept formatting and comments flexible and verified that validation does not execute accepted
  source effects or rejected proposal effects.
- Replayed the same 104 stored model responses without calling Ollama. Six proposals are newly
  rejected for omitting `accuracy`; no previously matching function is rejected. The default
  prompt now has 19 accepted and V1-matching functions out of 26. All 26 V1 references still pass.

### Decisions

- Reuse one full-body comparison rather than adding a second rule set for parameter-free tasks.
- Preserve parameter-substitution evidence and the stricter assertion-block guard unchanged.
- Keep prompts, JSON schemas and deterministic project generation unchanged. Model proposals
  remain non-executed review artifacts, not an alternative project-writing path.
- Treat the convergence of acceptance and AST-match counts as a consequence of the strict
  validator, not proof of runtime correctness or improved model accuracy.

### Open questions

- Strict AST fidelity also rejects equivalent rewrites and cannot justify arbitrary refactorings.
- Independent references and held-out notebooks are needed beyond this small synthetic corpus.

### Next step

- Build independent reviewed evaluation examples and specify isolated behavioral checks before
  widening the accepted transformations or integrating model proposals into project generation.

## 2026-09-27 - Exact parameter substitutions enforced in node proposals

### Completed

- Added validator v3: parameterized function bodies must match original source after the exact
  V1-derived substitutions, excluding the already validated terminal return.
- Added adversarial checks for nested lists, ignored and swapped arguments, argument overwrites,
  non-target changes, missing or ambiguous evidence, and non-execution of untrusted expressions.
- Replayed 104 recorded responses from prompt experiments v1 through v4 with unchanged requests,
  notebook hashes and reference functions, without contacting Ollama.
- Detected six formerly accepted invalid proposals: three ignored parameters in v2 responses and
  three nested-list substitutions in v3 responses. Default v1 stays at 21 accepted / 19 matching
  functions out of 26; v4 stays at 20 / 18. All 26 V1 reference functions still pass.

### Decisions

- Require whole-body AST preservation for parameterized tasks rather than allowing arbitrary
  rewrites around a correctly placed argument. Potentially equivalent refactorings also fail.
- Keep parameter-free tasks and the conservative assertion-block guard unchanged. The validator
  does not patch, execute, or write proposals into projects.
- Retain prompt v1 by default, optional evidence prompt v4, request/response schema `1.0` and
  benchmark schema `1.1`; record the changed validator identity in every new report.
- Store raw replay reports locally under ignored `generated/`, not in the public repository.

### Open questions

- Broader parameter patterns and substitutions inside assertion-containing blocks need explicit
  transformation rules before widening acceptance.
- Static acceptance does not establish runtime configuration validity or behavioral equivalence.

### Next step

- Address remaining source-statement and import-placement deviations using reviewed examples,
  then broaden independent evaluation and design isolated behavioral comparisons.

## 2026-09-22 - Comparative planner benchmark runner implemented

### Completed

- Added a reusable runner that analyzes each corpus notebook once and evaluates named planners over
  the same static facts.
- Added per-case planning latency, deterministic validation status, semantic fallback detection,
  and the existing structure-quality metrics.
- Added aggregate exact-match, valid-plan, fallback, total-latency, and mean-latency statistics.
- Added planning benchmark schema `1.0` with source paths and SHA-256 identities.
- Added a CLI `benchmark` command that compares deterministic and local hybrid planners and emits
  JSON to stdout.

### Decisions

- Timing covers planner execution only so notebook loading and static analysis do not distort model
  comparisons.
- Hybrid CLI runs include the local model name in the planner label.
- Provider failures remain measured fallbacks rather than aborted benchmark runs.
- Live Ollama execution stays opt-in and outside the default CI suite.
- Generated-code behavior, reviewer corrections, tokens, energy, and cost require separate future
  evaluation contracts.

### Open questions

- Select the first local models and hardware tiers for controlled measurements.
- Decide which aggregate thresholds should gate a V2 preview.
- Add broader, rights-cleared notebooks before treating results as representative.

### Next step

- Install Ollama locally, select an initial lightweight model, run the benchmark, and record the
  first measured baseline without committing model weights or private notebook content.

## 2026-09-22 - Explicit planner selection exposed

### Completed

- Added public deterministic and hybrid planner modes plus a planner construction helper.
- Added explicit planner selection and local Ollama model, URL, and timeout settings to the Python
  path-planning API.
- Added the same options to the CLI `plan` and `generate` commands.
- Added concise configuration errors for missing models, invalid local-provider settings, and
  incompatible custom-planner options.
- Documented deterministic defaults, hybrid opt-in, and fallback behavior.

### Decisions

- Deterministic planning remains the zero-configuration default in every public entrypoint.
- Hybrid mode requires an explicit downloaded Ollama model name; the project does not silently
  select or download a model.
- Custom planner injection remains supported and cannot be mixed with built-in Ollama settings.
- Provider availability is a planning outcome, not a CLI configuration error, so it continues to
  produce a reportable deterministic fallback.

### Open questions

- Select candidate local models after benchmarking them on the versioned corpus.
- Decide whether generation should write the conversion report beside the generated project.

### Next step

- Run controlled local-model benchmarks on the planning corpus and record semantic quality,
  fallback rate, latency, memory requirements, and recommended hardware tiers.

## 2026-09-22 - Safe hybrid plan assembly implemented

### Completed

- Added `HybridSemanticPlanner` as a provider-backed implementation of the planner protocol.
- Added deterministic assembly for semantic task renaming and adjacent task grouping.
- Recomputed task interfaces, source, diagnostics, and renamed parameters from V1 evidence rather
  than trusting model-provided executable details.
- Added provider, model, prompt, review-note, interface-adjustment, and fallback diagnostics to
  conversion reports.
- Added deterministic fallback for provider and assembly failures and bypassed providers for
  statically blocked notebooks.
- Verified renamed parameterized nodes through generated Kedro source.

### Decisions

- Semantic suggestions may change structure but cannot replace static facts.
- The first assembler groups only complete, adjacent deterministic tasks to preserve execution
  order and source provenance.
- Suggested interfaces are evaluation signals; final executable interfaces are derived from V1.
- Non-default pipeline IDs remain unsupported until generation and registry wiring support
  multiple pipelines end to end.

### Open questions

- Define an open semantic intent field without introducing a closed task taxonomy.
- Define safe statement-level splitting for transformations that contain several independent
  operations in one notebook cell.
- Add multi-pipeline generation before accepting arbitrary semantic pipeline assignments.

### Next step

- Add explicit deterministic or hybrid planner selection to the Python API and CLI while keeping
  deterministic planning as the default.

## 2026-09-22 - Local Ollama semantic provider implemented

### Completed

- Added an Ollama provider for non-streaming structured chat completions through the standard
  library HTTP client.
- Passed the semantic response JSON Schema to Ollama and selected deterministic temperature-zero
  generation.
- Added configurable request timeout and maximum response size.
- Normalized timeout, connection, HTTP, generation, malformed-envelope, and oversized-response
  failures into stable provider errors.
- Added offline tests for the exact HTTP request, orchestration integration, failure handling, and
  local URL restrictions.

### Decisions

- The adapter accepts only loopback HTTP URLs and rejects known Ollama cloud-model tags.
- Strict local isolation must also be enforced in Ollama with cloud features disabled because a
  local server can proxy cloud inference.
- Remote transmission requires a separate consent and credential design.
- Ollama and model installation remain optional and are excluded from default CI.
- Structured provider output still cannot reach Kedro generation before hybrid plan assembly and
  deterministic validation.

### Open questions

- Select candidate local models only after measuring them on the reviewed planning corpus.
- Define whether retries belong in the provider adapter or a provider-neutral policy wrapper.
- Define the accepted-suggestion merge algorithm and deterministic task-ID assignment.

### Next step

- Assemble accepted semantic suggestions into a `ConversionPlan` while preserving static facts,
  deterministic IDs, diagnostics, and fallback behavior.

## 2026-09-22 - Deterministic fake semantic provider implemented

### Completed

- Added a provider-neutral raw completion protocol and provider request contract.
- Added deterministic `planning-v1` prompt rendering with explicit static-evidence rules.
- Added a configurable fake provider that records calls and returns fixed JSON or fixed expected
  failures without I/O.
- Added orchestration for parsing, static cross-validation, invocation traces, and explicit V1
  fallback.
- Tested valid output, provider timeout, malformed JSON, semantically invalid output, unsupported
  prompt versions, and unexpected provider errors.

### Decisions

- Providers own transport only; they do not validate or merge their output.
- Only expected `SemanticProviderError` and response-contract failures trigger fallback.
- Configuration errors and programming errors are not hidden behind fallback.
- A valid semantic response remains a suggestion until a separate hybrid assembly step produces
  and validates a final `ConversionPlan`.

### Open questions

- Define HTTP timeout, retry, cancellation, and local endpoint configuration for the first real
  adapter.
- Decide whether the initial local adapter should target Ollama only or a small generic HTTP
  interface shared by compatible runtimes.

### Next step

- Implement an optional local Ollama adapter through the standard library HTTP client, without a
  provider SDK dependency.

## 2026-09-22 - Structured semantic suggestion contracts implemented

### Completed

- Added versioned, immutable request, response, task suggestion, invocation trace, and result
  contracts for semantic planning.
- Added deterministic request and response serialization plus a strict structured-output JSON
  schema.
- Added cross-validation against V1 facts and the deterministic baseline plan.
- Added valid and invalid contract fixtures and documented the provider trust boundary.

### Decisions

- Static facts and the deterministic plan remain authoritative; a model can suggest grouping,
  naming, interfaces, parameters, and pipeline assignment but cannot invent or drop source facts.
- Provider and model metadata are attached by the orchestrator rather than trusted from model
  output.
- Planning response validation and generated-code review remain separate gates.
- Contract fixtures test compatibility; the reviewed planning corpus measures planner quality.

### Open questions

- Define how accepted suggestions are converted into deterministic task IDs and a final
  `ConversionPlan`.
- Decide which prompt context can be reduced for small local models without losing provenance.

### Next step

- Implement a deterministic fake provider and orchestration path for prompt, parsing, trace,
  failure, and fallback tests.

## 2026-09-22 - Versioned planning evaluation corpus implemented

### Completed

- Added immutable contracts and deterministic JSON serialization for reviewed planning cases.
- Added four approved V1 cases covering 26 task structures across the existing notebook fixtures.
- Preserved source hashes, cell and statement provenance, raw code, node names, inputs, outputs,
  parameters, diagnostics, and expected pipeline assignments.
- Added dimension-level planning metrics and exact-match evaluation.
- Established the deterministic planner as an exact-match baseline on all four reviewed cases.

### Decisions

- Planning and generated-code evaluation use separate datasets so their failures remain
  attributable.
- Proposed tasks are matched to reviewed tasks by source boundaries, not by predicted names.
- Controlled fixtures seed the evaluation system but do not constitute a representative accuracy
  benchmark for real-world notebooks.
- Only explicitly approved examples can enter the gold corpus.

### Open questions

- Define provenance, licensing, and redaction metadata for real-world notebook cases.
- Decide the minimum corpus size and diversity required before fine-tuning a planner.
- Define separate code-generation and reviewer datasets after the semantic response contract.

### Next step

- Define versioned request and response contracts for structured semantic planner suggestions.

## 2026-09-22 - Provider-neutral semantic planner boundary implemented

### Completed

- Added the `SemanticPlanner` protocol for conversion planning from `NotebookFacts`.
- Wrapped the V1 rules in `DeterministicSemanticPlanner` without changing their behavior.
- Allowed callers to inject a planner into `plan_notebook_path`.
- Kept deterministic planning as the default for the Python API and CLI.
- Added tests for protocol conformance and planner injection.

### Decisions

- Planner implementations consume deterministic facts and return the existing validated
  `ConversionPlan` contract.
- Provider selection remains an orchestration concern and does not enter the analyzer or Kedro
  generator.
- The initial CLI remains deterministic until provider configuration and failure behavior are
  explicitly defined.

### Open questions

- Define the versioned request and response contracts used by an LLM-assisted planner.
- Decide how planner identity and model metadata should be recorded in conversion reports.

### Next step

- Build a versioned planning evaluation corpus from the reviewed V1 fixtures.

## 2026-09-22 - Deterministic MVP release prepared

### Completed

- Documented the `0.1.0` deterministic MVP capabilities and known limitations.
- Added release installation and quick-start instructions.
- Defined a reproducible annotated-tag and GitHub Release process.
- Added a tag-triggered workflow that validates the version, runs deterministic checks, builds
  distributions, and creates a draft GitHub Release.

### Decisions

- The deterministic V1 milestone is released as `0.1.0`, not `1.0.0`, while the public API and
  supported notebook subset continue to evolve.
- Git tags are immutable release snapshots; feature development continues from `main`.
- GitHub releases remain pre-releases during the `0.x` series.
- PyPI publication is deferred until package naming and publication policy are finalized.

### Open questions

- Decide when the package is ready for trusted publishing to PyPI.
- Decide which compatibility guarantees begin with the first stable `1.0.0` release.

### Next step

- Tag the merged release commit as `v0.1.0`, publish the generated draft release, then begin the
  provider-neutral semantic planner protocol for V2.

## 2026-09-22 - V2 hybrid planning roadmap defined

### Completed

- Documented the conversion contract from notebook facts to explicit workflow steps and faithful Kedro nodes.
- Replaced the hypothetical LLM section with a concrete hybrid-planning architecture.
- Split the roadmap into the completed deterministic V1 foundation and four measurable V2 phases.
- Updated the project status to reflect the working planner, report, validator, and Kedro generator.

### Decisions

- Static analysis remains authoritative and the deterministic mode remains the default.
- LLM assistance is optional, provider-neutral, validated, traceable, and visible during review.
- The LLM may propose semantic structure and node code but cannot write directly to the generated project.
- Behavioral equivalence, not merely successful execution, remains the conversion target.

### Open questions

- Choose the first optional provider adapter after the provider-neutral contract is implemented.
- Define the initial benchmark corpus and acceptable V2 preview thresholds.
- Specify the redaction and consent policy for remote providers.

### Next step

- Introduce the provider-neutral `SemanticPlanner` protocol while preserving the current deterministic planner as the default implementation.

## 2026-09-21 - Structured parameters made readable in reports

### Completed

- Rendered structured sequence parameters as readable list literals in Markdown reports.
- Rendered structured mapping parameters as readable dictionary literals in Markdown reports.
- Added unit coverage for pandas `drop(columns=...)` and `fillna({...})` parameter shapes.

### Decisions

- Report values use the same deterministic representation as generated Kedro configuration.
- The immutable tuple representation remains an internal planning detail and is not exposed to reviewers.

### Open questions

- Decide whether dataframe schema hints should validate extracted column names.
- Select the next pandas operations to support, starting with `rename` or `replace`.

### Next step

- Add schema-aware diagnostics for selected pandas operations or support another common pandas transformation pattern.

## 2026-09-11 - Pandas preprocessing parameter extraction implemented

### Completed

- Extracted selected literal pandas preprocessing arguments into `ConversionPlan` parameters.
- Supported `fillna(value=...)`, positional `fillna({...})`, and `drop(columns=[...])`.
- Rewrote generated Kedro node code to consume those pandas arguments through `params:` inputs.
- Extended generated `parameters.yml` rendering to preserve simple lists and string-keyed mappings.
- Added planner, integration, generation, and end-to-end coverage for pandas parameterized preprocessing.

### Decisions

- Structured parameter values remain immutable in the planning IR and are rendered back to YAML lists or mappings during generation.
- Sklearn parameter extraction remains limited to scalar JSON-compatible literals.
- `assign` expressions are not parameterized yet because they often depend on dataframe columns or arbitrary expressions.

### Open questions

- Decide whether dataframe schema hints should validate extracted `drop(columns=...)` values.
- Decide how to parameterize simple `assign` constants without obscuring column-expression logic.
- Add support for more dataframe operations such as `rename`, `replace`, and joins.

### Next step

- Improve review/report rendering for structured parameter values, or add dataframe schema diagnostics around selected pandas operations.

## 2026-09-11 - Pandas preprocessing naming patterns implemented

### Completed

- Added deterministic task naming for simple pandas dataframe rewrites:
  `dropna` as `clean_data`, `fillna` as `impute_missing_values`, and `assign` as `engineer_features`.
- Kept existing mixed feature-preparation cells named from Markdown headings instead of over-classifying them as cleaning tasks.
- Added a pandas preprocessing reference notebook with missing-value imputation and feature engineering.
- Added integration coverage for pandas preprocessing task names and dataframe redefinition flow.
- Added end-to-end equivalence coverage comparing the pandas preprocessing notebook accuracy with the generated Kedro pipeline.
- Reached 100% statement and branch coverage with 171 passing tests.

### Decisions

- The first pandas support improves semantic naming only; generated code still preserves the source pandas expressions.
- Patterns trigger on direct dataframe rewrites to keep the heuristic conservative.
- Argument parameterization for pandas transformations remains separate from naming.

### Open questions

- Decide which pandas arguments should become Kedro parameters.
- Add support for joins, groupby aggregations, and column normalization patterns.
- Decide whether dataframe schema hints belong in `ConversionPlan`.

### Next step

- Add pandas parameter extraction for simple literal `fillna` and selected `drop`/`assign` arguments, or add richer data-source catalog support.

## 2026-09-11 - StandardScaler preprocessing pattern implemented

### Completed

- Added a scaled reference notebook fixture using `StandardScaler`.
- Recognized scaling cells using `fit_transform` and `transform` as `scale_features` tasks.
- Extracted literal `StandardScaler(with_mean=..., with_std=...)` parameters into Kedro configuration.
- Rewrote generated scaler construction to consume Kedro `params:` inputs.
- Added integration coverage for the planned scaling task and its parameters.
- Added generated-project tests for scaler imports, node signatures, parameterized source, and pipeline parameter wiring.
- Added end-to-end equivalence coverage comparing the scaled notebook accuracy with the generated Kedro pipeline.
- Reached 100% statement and branch coverage with 168 passing tests.

### Decisions

- The first sklearn preprocessing support is intentionally limited to explicit `StandardScaler` usage in sequential code.
- Scaling task naming is triggered only when transform calls produce `_scaled` outputs.
- Broader sklearn pipeline and `ColumnTransformer` support remains out of scope until represented by dedicated fixtures.

### Open questions

- Add support for `fit_transform` outputs that do not use `_scaled` suffixes.
- Decide how to model reusable transformer objects in the catalog or as intermediate memory datasets.
- Add `ColumnTransformer` and sklearn `Pipeline` support after simple transformer patterns are stable.

### Next step

- Add more pandas transformation patterns such as `assign`, `fillna`, and `merge`, because they are common before sklearn preprocessing.

## 2026-09-11 - Reviewable plan diagnostics implemented

### Completed

- Added `PlanDiagnostic` records to `ConversionPlan`.
- Emitted deterministic plan diagnostics for fallback task names, inherited source diagnostics, unresolved external inputs, and tasks without data outputs.
- Added blocking plan diagnostics for source-level blockers that prevent task planning.
- Rendered plan diagnostics in the Markdown conversion report.
- Updated planner and reporting tests for the new review signals.
- Reached 100% statement and branch coverage with 164 passing tests.

### Decisions

- Plan diagnostics are review notes, not validation failures by default.
- Diagnostics use stable `PDxxx` codes so future CLI or UI surfaces can filter them.
- The current diagnostic payload is intentionally small: code, severity, message, and optional task ID.

### Open questions

- Decide whether plan diagnostics should carry source cell IDs directly.
- Decide whether warnings should be suppressible once reviewed.
- Add richer diagnostic messages using source diagnostic details rather than only inherited codes.

### Next step

- Expand pandas and scikit-learn semantic patterns now that the review and validation surfaces can expose uncertainty.

## 2026-09-11 - Conversion plan validation implemented

### Completed

- Added `validate_conversion_plan(plan)` as a public API.
- Added `ConversionPlanValidationError` for plans that are unsafe to generate.
- Validated blocking diagnostics, duplicate task IDs, duplicate task names, duplicate catalog dataset names, duplicate parameter names, duplicate parameter function arguments, invalid task identifiers, and unknown task parameter references.
- Wired CLI `generate` to validate plans before writing files.
- Extended friendly CLI error handling to plan validation failures.
- Added unit tests for valid plans, each validation category, package exports, and blocked CLI generation.
- Reached 100% statement and branch coverage with 163 passing tests.

### Decisions

- Plan validation lives in the semantic boundary because it checks conversion-plan intent before generator-specific rendering.
- The Kedro generator keeps its local safety checks, but CLI generation now performs explicit validation first.
- The first validation API raises a concise exception instead of returning a richer report object.

### Open questions

- Decide whether validation should return structured findings for machine-readable CLI and CI output.
- Add diagnostic messages to blocked-plan validation once `ConversionPlan` preserves more diagnostic detail.
- Decide whether generated projects should embed a copy of the validation report.

### Next step

- Add richer plan diagnostics for ambiguous or unsupported notebook patterns so validation/reporting can explain conversion risk beyond hard syntax blockers.

## 2026-09-11 - Friendly CLI errors implemented

### Completed

- Caught expected notebook loading and project generation errors at the CLI boundary.
- Printed concise `Error: ...` messages to stderr instead of exposing stack traces.
- Returned a stable non-zero exit code for expected CLI failures.
- Preserved raw propagation for unexpected programming errors.
- Added CLI tests for missing notebook files and existing output directories.
- Reached 100% statement and branch coverage with 155 passing tests.

### Decisions

- Error formatting belongs in `cli.py`, not in lower-level loading, planning, or generation modules.
- The first stable failure exit code is `1` for expected operational errors.
- `argparse` remains responsible for command syntax errors.

### Open questions

- Decide whether distinct expected error categories should receive distinct exit codes.
- Decide whether CLI errors should support a machine-readable JSON mode.
- Add friendlier context for plans blocked by diagnostics.

### Next step

- Add explicit plan validation/reporting for blocked diagnostics before generation so users can see why a notebook cannot be converted.

## 2026-09-11 - Kedro generation CLI implemented

### Completed

- Added `notebook-to-kedro generate NOTEBOOK OUTPUT_DIR`.
- Wired generation through the existing public planning and Kedro generation APIs.
- Added optional `--project-root` and `--package-name` support.
- Printed the generated project destination and created file list to stdout.
- Covered successful generation, project-root normalization, and existing-destination rejection.
- Reached 100% statement and branch coverage with 154 passing tests.

### Decisions

- The CLI now supports the full manual flow: run `plan`, review the report, then run `generate`.
- Generation errors still propagate from the underlying API for now, keeping this feature focused.
- Output lists created paths directly so shell users can inspect or redirect it without extra parsing rules.

### Open questions

- Decide CLI error formatting for user-facing failures.
- Decide whether `generate` should optionally print or save the report before writing files.
- Add an `--output` option for reports if redirecting stdout is not enough.

### Next step

- Add friendly CLI error handling for notebook load errors and project generation errors.

## 2026-09-11 - Minimal planning CLI implemented

### Completed

- Added a `notebook-to-kedro` console script.
- Implemented `notebook-to-kedro plan NOTEBOOK`.
- Wired the command through the public planning and reporting APIs.
- Added optional `--project-root` support for portable notebook paths in reports.
- Added CLI unit tests for successful report output, project-root normalization, and missing commands.
- Reached 100% statement and branch coverage with 151 passing tests.

### Decisions

- The initial CLI only exposes planning/reporting, because generation still benefits from explicit review.
- CLI parsing stays thin and delegates analysis, planning, and reporting to existing public APIs.
- The command writes Markdown to stdout so it can be redirected to a file or viewed directly.

### Open questions

- Decide CLI error formatting for notebook load and generation failures.
- Add a `generate` command once report review and plan validation are sufficiently explicit.
- Decide whether report output should support `--output`.

### Next step

- Add a CLI `generate` command that creates a Kedro project from a notebook path after the static planning path is available from the terminal.

## 2026-09-11 - Conversion report renderer implemented

### Completed

- Added `render_conversion_report(plan)` as a public API.
- Rendered deterministic Markdown summaries for conversion plans.
- Included proposed task candidates with source cells, inputs, outputs, parameters, and diagnostics.
- Included catalog datasets, extracted parameters, and blocking diagnostic codes.
- Added Markdown escaping for table-sensitive values.
- Covered complete, empty, blocked, and escaping cases in unit tests.
- Reached 100% statement and branch coverage with 148 passing tests.

### Decisions

- The first report format is Markdown because it is readable in terminals, PRs, and docs.
- Reporting depends only on `ConversionPlan`; it does not import Kedro or re-read notebooks.
- Empty sections are explicit instead of omitted so reviewers can distinguish "none found" from missing output.

### Open questions

- Decide whether future reports should include diagnostic messages, not only codes.
- Decide whether to add JSON report output for machines and CI annotations.
- Decide how the future CLI should write or print reports.

### Next step

- Add a minimal CLI for planning/reporting so a user can run the static review flow from a notebook path.

## 2026-09-11 - Readable deterministic node names implemented

### Completed

- Added deterministic task naming before parameter extraction.
- Derived task names from recognized source patterns such as split, train, predict, evaluate, and load.
- Used the nearest preceding Markdown heading as a fallback naming signal.
- Kept generated names as valid Python identifiers and made duplicates deterministic with numeric suffixes.
- Renamed extracted parameter keys to follow the readable node names, such as `split_data.test_size`.
- Updated unit, integration, generation, and end-to-end expectations.
- Reached 100% statement and branch coverage with 143 passing tests.

### Decisions

- Source patterns take precedence over Markdown headings because they are tied to executable evidence.
- Markdown headings are still useful review signals for transformation cells without recognized library calls.
- `cell_0000` remains the final fallback when no reliable semantic cue exists.

### Open questions

- Decide whether to expose naming confidence or provenance in `ConversionPlan`.
- Add richer transformation naming beyond the current ML workflow patterns.
- Decide when a naming proposal should require human review instead of being accepted automatically.

### Next step

- Add conversion report output so users can review planned nodes, parameters, catalog inputs, and diagnostics before trusting the generated project.

## 2026-09-11 — Selected Kedro parameter extraction implemented

### Completed

- Added `ParameterValue` records to `ConversionPlan`.
- Extracted literal parameters from supported scikit-learn calls:
  `train_test_split(test_size=..., random_state=...)` and
  `RandomForestClassifier(n_estimators=..., random_state=...)`.
- Attached extracted parameter names to their task candidates.
- Generated `conf/base/parameters.yml` for extracted values.
- Rewrote generated node code to use function arguments instead of hardcoded keyword literals.
- Wired generated Kedro nodes with `params:<name>` inputs.
- Updated end-to-end tests to load generated parameters into the in-memory Kedro catalog.
- Reached 100% statement and branch coverage with 141 passing tests.

### Decisions

- The first parameter extraction pass is deterministic and limited to literal JSON-compatible values.
- Parameter keys are cell-scoped, such as `cell_0006.test_size`, until semantic node naming exists.
- Unsupported or non-literal keyword values remain in source code rather than being guessed.

### Open questions

- Decide how reviewed semantic node names should rename parameter keys.
- Decide whether repeated parameter values should be deduplicated across nodes.
- Extend parameter extraction to pandas and user-defined transformation thresholds.

### Next step

- Generate more reviewable node names from notebook headings or simple source patterns.

## 2026-09-11 — File-backed CSV catalog fixture implemented

### Completed

- Added a second reference notebook that loads a local CSV with `pd.read_csv`.
- Added a small deterministic tabular classification CSV fixture.
- Extended `ConversionPlan` with proposed catalog datasets.
- Detected simple `pd.read_csv("...")` assignments as CSV catalog inputs.
- Skipped CSV loading cells when creating task candidates so generated nodes consume catalog inputs.
- Generated `conf/base/catalog.yml` entries with `kedro_datasets.pandas.CSVDataset`.
- Copied detected source CSV files into the generated project's `data/01_raw/` directory.
- Added unit, integration, and end-to-end coverage for the file-backed workflow.
- Verified that the generated Kedro pipeline matches the source notebook final accuracy for the CSV-backed fixture.

### Decisions

- The first catalog pattern requires a literal string filepath in a direct `read_csv` assignment.
- The generated project declares `kedro-datasets[pandas]` when CSV catalog support is used.
- End-to-end tests still execute with in-memory datasets while loading the generated-project copy of the CSV.

### Open questions

- Add support for parameter extraction before broadening catalog formats.

### Next step

- Extract simple literal parameters such as `test_size`, `random_state`, and `n_estimators` into a generated `parameters.yml`.

## 2026-09-10 — Generated pipeline equivalence test implemented

### Completed

- Added an end-to-end test for the reference notebook-to-Kedro path.
- Executed the source notebook with `nbclient` to obtain the expected final accuracy.
- Generated a Kedro project from `plan_notebook_path` and `generate_kedro_project`.
- Imported the generated pipeline package from the temporary project source tree.
- Ran the generated Kedro pipeline with `SequentialRunner` and in-memory datasets.
- Compared the generated pipeline's final `accuracy` output with the executed notebook output.
- Reached 100% statement and branch coverage with 130 passing tests.

### Decisions

- The first equivalence check compares the final accuracy because it is the stable observable output already exposed by the reference notebook.
- The generated pipeline is executed in memory to avoid introducing catalog files before the file-backed dataset fixture exists.
- Intermediate predictions are not compared yet because Kedro may release intermediate in-memory datasets after execution.

### Open questions

- Decide which intermediate artifacts should be persisted or captured for richer equivalence checks.
- Add a file-backed fixture before implementing catalog generation.
- Decide how to separate fast default tests from heavier end-to-end validation as the suite grows.

### Next step

- Add a second fixture with file-backed tabular input and generate a minimal Kedro catalog for it.

## 2026-09-10 — Minimal Kedro project skeleton generator implemented

### Completed

- Added a Kedro generation boundary that consumes `ConversionPlan`.
- Generated a minimal project skeleton with `pyproject.toml`, package files, pipeline registry, nodes, and pipeline definition.
- Rendered task candidates as node functions while preserving source code and notebook imports.
- Remapped repeated symbol outputs to unique Kedro dataset names such as `df__cell_0005`.
- Rejected existing destinations to avoid silent overwrites.
- Rejected generation when blocking diagnostics are present.
- Exposed `generate_kedro_project` through the package-level API.
- Added tests that import the generated Kedro pipeline and verify the reference fixture produces six nodes.

### Decisions

- The first generator targets an importable skeleton before running a full Kedro project.
- Generated project dependencies include Kedro, pandas, and scikit-learn for the controlled reference fixture.
- Dataset names are derived from source symbols, with version suffixes only when a symbol is redefined.
- Catalog generation, parameter extraction, and project execution are deferred to later increments.

### Open questions

- Decide how generated projects should declare catalog entries for file-backed datasets.
- Decide how task candidates should be reviewed or renamed before rendering production node names.
- Decide whether mutable estimator flows should remain single-cell nodes or become explicit train/predict abstractions.

### Next step

- Add an end-to-end fixture that executes the generated Kedro pipeline and compares observable outputs with the source notebook.

## 2026-09-10 — Minimal task planner implemented

### Completed

- Added immutable `ConversionPlan` and `TaskCandidate` contracts for proposed Kedro-oriented tasks.
- Added a deterministic `plan_tasks` planner that creates one task candidate per analyzable code cell with data outputs.
- Skipped markdown, raw, empty, and import-only cells.
- Derived task inputs from resolved dependencies plus unresolved non-import reads that still require review.
- Exposed `plan_notebook_path` as a package-level API that loads, analyzes, and plans a notebook path.
- Added unit and integration coverage for planning the reference notebook.

### Decisions

- The first planner is deterministic and does not use an LLM.
- Planning stops when blocking diagnostics are present in the source facts.
- Task names are stable cell-derived identifiers until semantic naming is introduced.
- The planner proposes task boundaries only; Kedro files are not generated in this increment.

### Open questions

- Decide how task candidates should be reviewed and renamed before generation.
- Decide how imports should be represented in the future generated module.
- Decide whether adjacent code cells should be merged before Kedro node generation.

### Next step

- Implement minimal Kedro project generation from reviewed task candidates for the controlled reference fixture.

## 2026-09-10 — Public analysis API implemented

### Completed

- Added `analyze_notebook_path` as the package-level entrypoint for loading and analyzing a notebook path.
- Reused the existing validated notebook loader and deterministic analyzer instead of adding a separate analysis path.
- Added unit coverage for the root package export.
- Added integration coverage for analyzing the reference notebook through the public API.

### Decisions

- The public API accepts file paths while the lower-level analyzer continues to accept an already loaded notebook model.
- The API returns `NotebookFacts` directly so downstream planning and reporting can build on the same canonical IR.
- CLI commands and human-readable reports remain out of scope for this increment.

### Open questions

- Decide whether the first user-facing report should be JSON-only, Markdown, or a typed report model.
- Decide how loader exceptions should be surfaced once a CLI or conversion report exists.

### Next step

- Implement a minimal task planner that groups analyzable code cells into Kedro-oriented task candidates without generating project files yet.

## 2026-09-10 — Cross-cell dependency resolution implemented

### Completed

- Added a dependency resolver that links a statement read to the most recent earlier data definition in physical cell order.
- Integrated dependency resolution into the deterministic analyzer output.
- Kept same-cell reads represented as statement facts without producing cross-cell dependency edges.
- Ignored imported names as dependency producers while still satisfying reads of imported bindings.
- Added `DF001` diagnostics for reads without a known producer or import binding.
- Added `DF002` diagnostics for repeated top-level data definitions.
- Updated the reference notebook analysis integration test to assert reviewed dependency symbols.
- Reached 100% statement and branch coverage with 116 passing tests.

### Decisions

- Dependency facts are cross-cell edges only because the current IR requires producer cells to precede consumer cells.
- The resolver uses physical source order and does not inspect execution counters or runtime object identity.
- Imported names remain symbol facts of kind `import` but do not produce dependency facts.
- Same-statement writes do not satisfy reads from that same statement.

### Open questions

- Decide whether same-cell producer/consumer relationships need their own fact type in a future schema version.
- Decide when execution counter inconsistency should emit `NB003`.
- Refine unresolved-read handling once local scope and function-body free-variable analysis are implemented.

### Next step

- Implement an analysis report or public `analyze` API that loads a notebook path and returns `NotebookFacts`.

## 2026-09-10 — Cell-level AST analysis implemented

### Completed

- Added a deterministic AST analyzer that consumes `LoadedNotebook` and returns `NotebookFacts`.
- Preserved non-code cells while extracting code-cell statements, imports, calls, reads, and writes.
- Recorded regular imports, from-imports, function definitions, class definitions, assignments, tuple/list unpacking writes, attribute reads, subscript reads, ordinary calls, and method calls.
- Added blocking diagnostics for invalid Python syntax, Jupyter magics, shell escapes, and dynamic execution calls.
- Added mutation warnings for known estimator-style mutating method calls such as `fit`.
- Categorized discovered symbols as imports, data, functions, classes, or unknown reads.
- Added unit tests for AST extraction and an integration test for the reference Iris notebook analysis.
- Reached 100% statement and branch coverage with 112 passing tests.

### Decisions

- The analyzer returns `NotebookFacts` with empty dependency facts until cross-cell dependency resolution is implemented.
- Cell-level reads include unresolved names as `unknown` symbols rather than emitting unresolved-dependency diagnostics in this increment.
- Calls are represented syntactically; referenced notebook packages are never imported by the analyzer.
- The initial mutation heuristic is deliberately narrow and currently covers selected estimator-style methods.

### Open questions

- Decide how broad the first mutation and side-effect heuristic should be beyond estimator-style method calls.
- Decide whether unresolved local reads should emit `DF001` during symbol construction or only after dependency resolution.
- Define how function body free variables should be reported once scope analysis is introduced.

### Next step

- Implement cross-cell symbol and dependency resolution from the collected cell-level reads and writes.

## 2026-09-10 — Notebook loader implemented

### Completed

- Added a notebook loading boundary with immutable source models for loaded notebooks and cells.
- Loaded notebooks through `nbformat` without converting their declared notebook format version.
- Validated that notebooks use `nbformat` major version 4 and are identified as Python through language metadata or kernelspec metadata.
- Preserved physical cell order, cell source, execution counters, kernel name, relative POSIX path, and source-content SHA-256.
- Added stable `NB001` and `NB002` loader errors for unsupported loading and language cases.
- Added unit tests for successful loading, rejected notebooks, defensive loader validation, and immutable loaded source models.
- Reached 100% statement and branch coverage with 98 passing tests.

### Decisions

- The loader returns notebook source models rather than `NotebookFacts`; AST analysis remains a separate component.
- Notebook format validation uses `nbformat.NO_CONVERT` so unsupported major versions are not silently upgraded during loading.
- Loader cell IDs are derived from physical source order instead of trusting optional notebook cell IDs.
- Paths emitted by the loader are relative to the selected project root when possible, with a file-name fallback outside that root.

### Open questions

- Decide whether loader errors should later be converted directly into `Diagnostic` records or remain exception-first until partial facts are available.
- Decide which notebook metadata fields beyond language and kernel should be preserved for semantic planning.

### Next step

- Implement cell-level AST analysis for supported Python code cells without resolving cross-cell dependencies yet.

## 2026-08-17 — NotebookFacts intermediate representation implemented

### Completed

- Implemented frozen, slotted dataclasses for notebook metadata, cells, statements, imports, calls, symbols, dependencies, and diagnostics.
- Added explicit enums for cell, import, symbol, and diagnostic categories.
- Enforced local and document-wide invariants at construction time.
- Implemented deterministic dictionary and JSON serialization.
- Implemented validated deserialization from dictionaries and JSON.
- Added unit and contract tests covering the complete public interchange schema.
- Reached 100% statement and branch coverage with 62 passing tests.

### Decisions

- The IR uses standard-library dataclasses rather than Pydantic for the deterministic core.
- Source facts are immutable after construction.
- Diagnostic blocking behavior is explicit and independent from severity.
- Notebook paths are relative and use POSIX separators in serialized output.
- Arbitrary nested diagnostic metadata is deferred; schema 1.0 supports immutable JSON primitives.
- Deserialization of `NotebookFacts` subclasses is rejected until an extension contract exists.

### Open questions

- Determine whether future schema versions need nested diagnostic detail values.
- Define the migration policy before publishing a second schema version.
- Decide which notebook metadata fields beyond kernel and language are relevant to semantic planning.

### Next step

- Implement the notebook loader that validates `nbformat` 4 Python notebooks and produces normalized cell source models without AST analysis.

## 2026-08-17 — Project architecture and uv tooling initialized

### Completed

- Documented the source-module boundaries, dependency direction, and test architecture.
- Defined Python, Kedro, notebook-format, and library-support compatibility levels.
- Recorded uv adoption in the first architecture decision record.
- Installed uv 0.12.5 and generated the cross-platform `uv.lock` file.
- Created the `src/` package skeleton with typed-package metadata.
- Configured Hatchling, Ruff, strict mypy, pytest, coverage, and pre-commit.
- Added unit and integration test directories with automated Iris notebook execution.
- Added a GitHub Actions matrix for Python 3.11, 3.12, and 3.13.
- Built the source distribution and wheel successfully.

### Decisions

- Python 3.12 is the primary development and strict-typing version.
- The initial compatibility matrix covers Python 3.11 through 3.13.
- The published runtime depends only on `nbformat`; ML and Kedro packages remain test dependencies.
- Kedro `>=1.5,<2` is the initial generated-project compatibility target.
- CI runs deterministic tests across the Python matrix and the complete integration suite on Python 3.12.
- GitHub Actions use a pinned `setup-uv` commit and a fixed uv version.
- Line endings are normalized to LF for source, configuration, documentation, and notebook files.

### Open questions

- Decide when Python 3.10 and 3.14 should enter the compatibility matrix.
- Define the first typed `NotebookFacts` implementation without prematurely adding Pydantic.
- Add a second file-backed notebook fixture for Data Catalog coverage.

### Next step

- Implement the immutable `NotebookFacts` domain models and their deterministic JSON serialization.

## 2026-08-17 — Reference notebook made executable

### Completed

- Replaced the nonexistent CSV input in `simple_training.ipynb` with scikit-learn's bundled Iris dataset.
- Added a deterministic, stratified train/test split and fixed model random state.
- Added a minimum accuracy assertion to make silent workflow regressions visible.
- Executed the full notebook through a real Jupyter kernel without persisting generated outputs.
- Confirmed an accuracy of `0.9` and 30 predictions on the test split.
- Updated the facts schema examples to reflect the executable data-loading cell.

### Decisions

- The first fixture uses a bundled dataset so it remains deterministic and requires no runtime network access.
- Notebook execution validation is separate from static analyzer tests, which must never execute source code.
- A later fixture will exercise file-backed input and Kedro Data Catalog generation independently.
- Future notebook-to-Kedro equivalence tests will compare observable values such as predictions and metrics, not only successful execution.

### Open questions

- Define the exact equivalence policy for floating-point metrics, arrays, and tabular outputs.
- Select the file-backed dataset and dataset format for the Data Catalog fixture.
- Decide whether executed reference outputs should be stored as snapshots or recomputed in CI.

### Next step

- Initialize the Python package and reproducible test dependencies, then automate reference-notebook execution in the test suite.

## 2026-08-16 — Deterministic analysis contract specified

### Completed

- Defined the accepted, warned, and rejected notebook constructs for the first milestone.
- Defined the versioned `NotebookFacts` interchange schema.
- Documented source provenance, symbols, calls, dependencies, and diagnostics.
- Added `simple_training.ipynb` as the first reference fixture.
- Validated the fixture as Jupyter `nbformat` 4.5 JSON.
- Verified that all Python code cells parse successfully without being executed.

### Decisions

- Static source facts will be extracted deterministically before any LLM is invoked.
- `NotebookFacts` will be the canonical typed representation and JSON interchange format.
- DataFrames may be offered as inspection views but will not be the source of truth.
- A future semantic planner will produce a separate `ConversionPlan` without modifying source facts.
- Diagnostic codes will be treated as public API once released.

### Open questions

- Choose the concrete Python model implementation: standard-library dataclasses, Pydantic, or a combination of both.
- Decide how much nested-scope detail belongs in schema version 1.0.
- Define the unsupported notebook fixtures required for each initial diagnostic code.

### Next step

- Initialize the Python package and quality tooling, then encode the documented IR as typed models.

## 2026-08-16 — English adopted as the project language

### Completed

- Translated the project documentation from French to English.
- Kept the MIT license in English.

### Decisions

- English is now the default language for documentation, source code, comments, diagnostics, commit messages, and future project artifacts.

### Open questions

- None for this documentation change.

### Next step

- Initialize the Python package skeleton and specify the first notebook fixtures before implementing the loader.

## 2026-08-16 — Project initialization

### Completed

- Clarified the target problem: automate the transition from a reasonably clean Data Science notebook to a structured Kedro project.
- Defined the initial functional scope and MVP boundaries.
- Proposed a staged architecture: loading, AST analysis, dependency resolution, intermediate representation, Kedro generation, and filesystem writing.
- Identified the primary risks: implicit state, mutations, side effects, Python scopes, parameter inference, and Kedro compatibility.
- Created `README.md` with the project context, goals, scope, and initial roadmap.
- Created this development journal.
- Initialized the local Git repository with `main` as its primary branch.
- Added the open-source MIT license.
- Created and connected the public `MipeyV/notebook-to-kedro` GitHub repository.

### Decisions

- The MVP will not depend on an LLM.
- The intermediate representation will remain separate from the Kedro generator.
- Initially, one convertible code cell will map to at most one task; automatic cell merging is deferred.
- Ambiguous cases must produce explicit diagnostics and may block generation.
- The first implementation milestone will focus on notebook analysis rather than Kedro generation.
- Generated Kedro projects will target an explicitly defined and tested version.

### Open questions

- Choose the minimum supported Python and Kedro versions.
- Define the exact matrix of supported, warned, and rejected constructs.
- Finalize the intermediate representation models.
- Choose a convention for explicit parameter extraction.
- Decide on the final project name and verify its availability before any package publication.

### Next step

- Initialize the Python package skeleton and specify the first notebook fixtures before implementing the loader.
