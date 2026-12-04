# Detailed project status

[Documentation index](../README.md)

Status: current implementation and compiler alignment reviewed on 2026-11-25; historical evidence follows.
Historical measurements retain their original corpus, runtime and limitations.

## Compiler vision alignment audit

The alignment audit inspected `main` commit `7fbc0fffec17e343cdc5dd3cddd996853882ec97`
(engine 0.2.0, extension 0.4.0) against code, contracts, tests, ADRs and recorded experiments.
The table also reflects later documented capabilities, including the selected-pipeline audit.
This documentation audit runs no model/provider experiment and grants no execution approval.

**Implemented** means a working bounded contract, not universal support. **Partial** means useful
implemented slices with major stated gaps. **Experimental** means isolated proposal/evaluation
paths or scoped measurements, not general acceptance. **Planned** means no current product contract.

| Compiler capability | Readiness | Implemented foundation and remaining boundary |
| --- | --- | --- |
| Parse and account for notebook sources | Implemented, bounded | Immutable `NotebookFacts`, AST/name dependencies and source-accounting guard; supported statement/read patterns only. See [source accounting](../reference/source-accounting.md). |
| Inspect structured Python sources | Partial | `FunctionalAnalysis` captures explicit functions from a saved module/notebook; selected package/resources are declared explicitly. No automatic whole-repository discovery. See [functional inspection](../reference/functional-blocks.md). |
| Diagnose architecture and ML hazards | Partial | Stable source/plan diagnostics, possible mutations, unsupported constructs, missing expectations and bounded fitted-alias guard. No general coupling/duplication, reproducibility, hidden-state or leakage audit. |
| Reconstruct data/execution graphs | Partial | Notebook dependencies and explicit `FunctionalWorkflowPlan` calls, ordered joins and selected shared values. Dynamic orchestration, unrestricted aliases and multi-module reconstruction remain unsupported. |
| Faithful restructuring into Kedro | Implemented, bounded | Existing notebook/functional renderers, selected parameter/catalog relocation, compilation and shared no-overwrite writer. No arbitrary function extraction, framework-neutral generator or in-place refactoring. |
| Reusable organizational standards | Partial | Versioned Kedro profiles choose one pipeline name and function/node prefixes. Enterprise rule evaluation, compliance scoring and corrective policies are planned; see [profiles](../guides/kedro-profiles.md). |
| Generated documentation, types and data checks | Partial | Google-style node docs, provisional/explicit finite types and opt-in bounded DataFrame metadata checks. Unknown types and schema/value/fitted-state gaps remain explicit. |
| Tests and behavioral verification | Partial | Supplied fixture/oracle regression generation, opt-in model prediction reload tests, selected paired source/Kedro and mutation checks. No complete equivalence, automatic independent business oracle or general resource/compliance suite. |
| Controlled execution | Partial | Explicit reviewed notebook-test snapshot, selected existing Python, timeout/cancellation, logs and postflight identities. No environment provisioning/lock verification, functional/arbitrary-project runner or security sandbox. See [validation](../reference/generated-project-validation.md). |
| Optional semantic assistance | Experimental | Loopback Ollama naming/grouping plus separate node/body proposal, benchmark and replay paths; no remote transport or automatic code-proposal acceptance. |
| Evaluation of engineering value | Experimental | Timed operations, pending human-effort forms and prepared synthetic agent comparisons. No measured general human savings, complete four-arm evaluation or enterprise-readiness evidence. |
| Local distribution and interfaces | Implemented, bounded | Python API/CLI, settings assistant, desktop VS Code, paired GitHub wheel/VSIX releases, [Windows first conversion](../guides/vscode-extension.md#first-conversion-on-windows) and engine startup recovery. PyPI/Marketplace publication and simplified generated-runtime setup remain planned. |
| Existing Kedro repository audit and corrections | Partial | E5a audits one selected static pipeline and two config files. E5b checks two profile conventions. E5c previews and exports a literal node-prefix replacement bound to reviewed bytes. Repository-wide reconstruction and patching remain planned. See the [audit scope](../reference/kedro-audit.md). |
| Greenfield, other targets, deep learning and optimization | Planned | Reviewed requirements, other backends/frameworks and objective-driven optimization need separate contracts; Kedro is the only generation target. |

The detailed matrix below retains feature-level evidence. The
[architecture reuse map](../reference/architecture.md#compiler-alignment-and-reusable-contracts)
and [delivery sequence](roadmap.md#compiler-delivery-sequence) describe gaps and priorities without
turning this audit into a feature implementation.

## Project status

The [read-only Kedro audit](../reference/kedro-audit.md) is the first E5 operation after the
alignment baseline. Its API and CLI recover bounded literal declarations and report the scope,
source locations and file identities. The optional YAML extra leaves base installation unchanged.
An [opt-in profile check](../reference/kedro-audit.md#check-an-architecture-profile) reports
matches, deviations and unknowns for the two scoped conventions.
An explicit [prefix correction plan](../reference/kedro-audit.md#review-a-node-prefix-correction)
can materialize the reviewed file in a new disjoint bundle.

| Capability | Current status |
| --- | --- |
| Paired release preparation | Engine 0.2.0 pairs with extension 0.4.0. The release-bundle tool checks versions/locks, wheel/source modules and compiled VSIX bytes before staging packages, notes, manifest and checksums. CI prepares review artifacts and smoke-tests the installed core-only engine; the tag workflow requires main ancestry and creates a draft, automatically marked prerelease for 0.x. Public/PyPI/Marketplace publication is not automatic; see [release process](../guides/releasing.md). |
| Explicit generated notebook validation | Separate API/CLI prepare/run operations bind current renderer files, source inputs, selected Python, worker policy and budget to a review hash. An approved run executes supplied tests in a private copy, with bounded logs/JUnit, cancellation/deadline outcomes and postflight identities. VS Code 0.4.0 exposes selection, review, confirmation, summary and logs. No installation, functional execution, scientific acceptance or generation-report promotion is implied; see [contract](../reference/generated-project-validation.md). |
| Visible notebook type/schema declarations | VS Code 0.3.2 presents existing node-types reports in Explorer and read-only summaries after Preview/Generate: declared classes, ordered DataFrame metadata/extra-column policy, untyped/schema gaps and prepared runtime task IDs. Missing/unsupported reports stay unavailable; runtime validation remains not_run and report errors preserve other evidence/publication. No schema inference, authoring or ML execution is added. |
| Bounded DataFrame metadata schemas | Notebook type schema 1.1 declares ordered columns, finite dtype labels and extra-column policies for existing DataFrame datasets. The existing enforcement option prepares readonly NVS001/NVS002 ValueError boundaries, active under -O, with no coercion/source changes. Reports retain schema gaps and not_run status; row/index/null/value/fitted-state checks remain outside scope. Schema 1.0 output remains unchanged; see [metadata contract](../reference/node-types.md#bounded-dataframe-schemas-in-version-11). |
| Runtime notebook class checks | Optional enforce_node_types wraps only declared boundaries with packaged stdlib checks: inputs before source, outputs before returning to Kedro. Explicit TypeError diagnostics survive Python -O; exact builtin scalars and isinstance object policies preserve identity/signatures and source exceptions. Generation remains static/not_run; original asserts, untyped data, parameter hints, schemas, business values and fitted-state gaps remain unchanged. See [runtime scope](../reference/node-types.md#optional-runtime-class-enforcement). |
| Explicit notebook dataset types | Opt-in source-bound declarations replace selected `Any` gaps with finite scalar/pandas/NumPy/sklearn types through the shared renderer, API/CLI/local settings and VS Code previews. Actual dataset-version bindings propagate to producers/consumers; unknown datasets/stale source block publication. A declaration report retains untyped gaps, runtime validation not_run and unsupported DataFrame schema validation. No inference/coercion/source repair or full typing guarantee; see [contract](../reference/node-types.md). |
| Generated node interfaces | Default wrappers have Google-style documentation, quoted annotations, scalar-default parameter hints and explicit `Any` gaps. Source assertions and other body instructions are preserved, with assertion counts and the Python `-O` limitation documented. No DataFrame/model type inference, strict generated-project typing guarantee or source repair is claimed. Provider contracts stay unchanged; see [boundary](../reference/source-accounting.md#generated-node-documentation-and-annotations). |
| Visible VS Code feedback | Version 0.3.1 reveals the panel after configuration selection and opens the summary after Inspect/Preview/confirmed generation. Actual host assertions check visibility and the active editor, including a folderless window. Presentation errors preserve operation/publication success; engine contracts are unchanged. |
| VS Code conversion summary | Extension 0.3.0 presents last-operation diagnostics/files, existing regression gaps and process elapsed time in a read-only summary. Explicit fixed financial journey imports display separate reported outcomes/timings and snapshot identity, with no automatic binding to current configuration or execution authentication. Generation remains static, human/training-only time unmeasured, invalid imports preserve previous results and post-publication report read errors retain generation success. No engine schema, transformation or execution contract changes. See [guide](../guides/vscode-extension.md#conversion-and-validation-summary). |
| Financial model user journeys | A fixed-case developer harness now composes configuration, measured inspect/preview/generate, fresh wheel installation, twelve delivered tests, Kedro CLI and exact-version prediction reload for both nested models/profiles. Explicit original-source capture supplies eight validation probes; seven runtime package versions match the reference. False-oracle controls and protected identities retain bounded installation/fidelity evidence. Machine times and pending human effort remain separate; the manual VS Code interaction is not exercised. See [journey scope](../evaluation/nested-financial-models.md#measured-installation-journeys). |
| Generated model reload tests | Explicit notebook regression schema 1.1 supplies predict/predict_proba probes and numeric oracles for a declared model leaf. Delivered pytest checks save in isolated temporary storage and reload the exact version in a fresh process. Plain/nested examples, profiles and negative controls are exercised in the selected locked runtime. Generation remains static/not_run; missing model-object oracles and original financial evidence remain unchanged. See [contract](../reference/generated-notebook-tests.md#explicit-persisted-model-prediction-checks). |
| Explicit notebook model output | Optional model_output binds one latest leaf to local versioned stdlib-pickle storage through API/CLI/local settings, requiring original source facts. Generation saves no model or infers runtime type. Both nested financial models pass selected-runtime fitted-state/prediction reload checks under both profiles/runners, CLI version preservation and fresh-process reload. Supplied regressions remain memory-only with unchanged missing model oracles. No new engine dependency or functional-workflow persistence contract is added; see [scope](../reference/model-outputs.md). |
| Fitted Pipeline alias guard | SA009 now rejects a bounded named-component reuse hazard across proposed task memory-copy boundaries. Direct import/assignment aliases, literal Pipeline/make_pipeline steps and direct fit calls are checked without importing sklearn or executing source. The original credit fitted-alias layout is refused before publication; model-owned access and local fitting/export remain eligible. This is a conservative diagnostic, not a general alias solver, repair or copy-policy change. See [scope](../reference/source-accounting.md#fitted-pipeline-aliases). |
| Nested financial estimators | Two nine-node authored examples reuse the original synthetic data with ColumnTransformer/Pipeline preprocessing and a temporally calibrated soft-voting ensemble. Eight selected Python 3.12 source/Kedro pairs match under both profiles/runners; fitted training subsets, nested probabilities, shipped tests/CLI and deliberate component mutations have checks. The historical fitted-alias failure remains recorded and is now blocked by SA009; temporal stacking preserves its original sklearn failure. Model persistence has a separate explicit declaration; no automatic nesting inference or broader alias guarantee is added. See [observations](../evaluation/nested-financial-models.md). |
| Synthetic banking/insurance cases | Two reproducible portfolios contain 4,200 credit and 5,040 policy records, with temporal cohorts, missingness, drift, dictionaries and explicit regressions. Each supported procedural layout generates ten nodes and two recognized parameters. Selected Python 3.12 source/Kedro checks match all leaf outputs under both profiles/runners; metrics/thresholds, held-out fitting isolation, shipped tests/CLI and score inversions have independent checks. SA002/SA008 layouts remain refused fixtures. Weak predictive outcomes and missing model oracles are retained; this adds controlled conversion evidence, not production risk models or broader notebook support. |
| Isolated procedural installation checks | The opt-in bootstrap now exercises six fixed functional/procedural variants with installed wheels, source-free tests and ordinary Kedro CLI execution. Procedural CLI observations and a deliberate in-memory prediction mutation have separate reports; inputs/configuration/source and original oracle gaps remain protected. A Windows Python 3.12 selected-version run passed all six; the original fresh-resolution scikit-learn DLL refusal remains recorded. The existing Linux Python 3.11/3.12/3.13 CI matrix runs the extended command; configured checks alone are not a passing-run claim. |
| Procedural mixed-cell notebooks | The original notebook path now handles leading imports, one exact local CSV load and business code in mixed cells without user-defined functions. Derived views retain original facts/IDs/spans; independent SA008 guards preserve first load and source-ordered data chains, block late/interleaved imports, independent tasks and raw catalog reloads. The public ML notebook generates four nodes and five parameters; real CSV/parameter/Kedro/CLI checks match source predictions and accuracy under both runners/profiles. Optional [procedural regressions](../reference/generated-notebook-tests.md) now ship explicit pinned CSV fixtures and JSON/numeric/array/flat pandas node/pipeline checks, with missing positive expectations reported. Arbitrary notebook scope/alias reconstruction, automatic model typing, further serializers and richer I/O remain future work. |
| Declared shared intermediate references | An optional closed shared_data policy 1.0 on source-ordered workflow schemas 1.2-1.7 admits named intermediate outputs consumed at least twice. Assign-mode storage and adjacent source ordering preserve identity/mutations within one process; catalog inputs, mutable parameters and undeclared reuse remain blocked. The original shared-buffer case now passes independent AST/identity/order/CLI/threaded acceptance and four shipped tests with a separate constructor oracle. Original inputs, minimum criteria and blocked observations remain unchanged. Process runners, general fan-out inference and aliased JSON node fixtures are unsupported. |
| Explicit regression exceptions | Regression schema 1.2 supports supplied expected JSON values or exact concrete built-in exception/message outcomes, using inline or pinned fixture storage. Pipeline failures must escape the declared node and leave no final JSON output in the fresh test workspace; setup/registry errors cannot satisfy them. The clipping notebook passes its original 14-shipped-test requirement in a separate new run, plus unchanged independent AST/runtime/CLI/threaded/mutation checks. Original comparison/follow-up records remain preserved. |
| Preserved helper control flow | Functional inspection/generation retain if/for/while, raise/pass and loop break/continue inside original functions, with conservative definite-local-binding checks and one terminal value return. Entrypoint graphs stay explicit; sharing requires the separate policy above. The original positive-only clipping follow-up passed 12 tests and independently matched two ValueError paths, leaving a historical delivery gap now closed by the separate explicit-exception increment above. |
| Fixture-backed regression contracts | Regression schema 1.1 captures SHA-pinned JSON scenario files under a 64 KiB manifest, 1 MiB/file and 8 MiB total limits. Immutable snapshots produce standalone hash-checked fixture suites through existing API/CLI/local operations. Inline 1.0 output stays compatible. The prior eight-step notebook passes 27 delivered tests plus independent runtime/CLI/threading/mutation checks with identical resolved expectations in a new fixture-backed run. Dynamic orchestration/unrestricted sharing and typed/file-reference/artifact oracles retain their limits. |
| Prospective effort comparison kits | API/CLI prepares pending tool/manual/general-assistant forms from complete stable generation measurements, with common source/criteria/setup fields and an inventory snapshot. Two controlled cases and one private prepared real workflow have static operation records and collection kits. Human intervals, acceptance and actual productivity comparisons remain uncollected. No business execution or new stopwatch is supplied. |
| One-prompt coding-agent evidence | An external fresh-context agent and the converter both passed independent Kedro/runtime/test/mutation checks on one prepared synthetic two-node functional script. Delivered tests passed 11/11 and 9/9 respectively. The approximate agent window was 319 s; preconfigured converter setup/operations took 0.356 s, with acceptance separate. These clocks have different boundaries; no human saving, cost or representative notebook comparison is established. See the [scoped observations](../reference/local-operations.md#one-prompt-agent-check). No provider transport was added. |
| Expanded prepared comparisons | Three additional frozen cases now pass for both methods: a functional ML notebook, four-node ordered join and preserved local package/resource. Independent behavior/threading/CLI/test/mutation checks passed for all six candidates. Agent production windows were approximately 194-234 s; converter in-process production was 0.399-0.435 s, with common acceptance separate. Public synthetic inputs/prompts and [aggregate observations](../experiments/prepared-agent-comparison.md) retain corrections and timing boundaries. Human effort and repeated-run distributions remain pending; boundary-focused results are recorded separately below. |
| Historical boundary-focused comparisons | At the frozen measurement revision, a [targeted batch](../experiments/prepared-agent-comparison.md#boundary-focused-extension) records three independently accepted coding-agent projects (79 delivered tests) and three blocked tool conversions with no project: an eight-step notebook's regression contract exceeds 64 KiB, loop/conditional helpers are unsupported, and shared mutable fan-out is unsupported. Errors, source identity/error behavior and all attempts remain preserved. Fast refusal establishes no conversion gain; engine rules/capabilities are unchanged. |
| Conversion effort measurements | Opt-in API/CLI times inspect/plan/generate and retains failed/blocked/interrupted/unfinished attempts without changing operation envelopes. Summaries bind declared human effort to current attempt inventories and optionally compare matching manual/general-assistant baselines. No human time is inferred; absent baselines produce no saving. Setup, installation, runtime validation and whole-journey elapsed time remain outside automatic timing. No real productivity gain is established yet. |
| Deterministic notebook conversion | Operational for the controlled subset in the compatibility policy. |
| Generation reliability | Public API enforces plan validation and compile-only Python preflight; contained/nonoverlapping copied targets and regular sources are checked before private preparation and rename publication. No overwrite option. |
| Source completeness | High-level notebook planning blocks unhandled/duplicated statements, task/import drift, unsupported catalog relocation and inconsistent source-derived parameters/dependencies. A separate read-only audit exposes every parsed statement. |
| Behavioral evidence | Controlled fixtures, independent task corpora and a draft complete-notebook pilot; no general equivalence or production-readiness claim. |
| AI assistance | Constrained hybrid planning is opt-in; code/body proposals and campaign preparation remain experimental and separate from normal generation. |
| Architecture profiles | Initial deterministic Kedro naming/organization slice: versioned JSON, one pipeline name, function/node prefix, review mappings and opt-in manifest. Broader enterprise standards remain proposed. |
| Greenfield project generation | Proposed; no specification-driven entrypoint or shared `ProjectSpec`. |
| Tests delivered in functional projects | Optional explicit JSON expectations produce standalone pytest node/pipeline regressions with missing expectations reported. Positive/negative controls use development dependencies; a separate trusted-example check builds/installs wheels in new environments and runs shipped tests plus the Kedro CLI. CI configures Python 3.11/3.12/3.13 bootstrap jobs; configured coverage is not a passing-run claim. |
| MLOps / enterprise platform | Future integrations, governance and packaging require validated needs and separate contracts. |
| Functional block inspection | Analysis-only API/CLI for explicit functions in `.py` and real notebook cells, including preserved structured helper bodies, with interfaces, function-reference graph, provenance and blockers. Schema 1.1 records terminal return expressions separately from observed return names; facts schemas are unchanged by body coverage. |
| Functional workflow conversion | Explicit entrypoints generate Kedro from scripts or notebooks, with JSON file I/O and scalar/flat candidate parameters. Schemas 1.0/1.1 keep linear data wiring; schema 1.2 preserves source order across independent calls and joins. Optional shared_data admits only declared intermediate reuse. Schema 1.3 copies one declared regular Python package/resources under its original import name, with inventory binding and compile-only checks. Schema 1.7 adds selected application distribution declarations and original layout. Business signatures, source, intermediate identity and single-use mapping rules are retained. Unrestricted fan-out, dynamic orchestration, cross-module discovery, dependency inference and typed persistent I/O remain future work. |
| Shared engine / local interface | Typed operations feed a desktop VS Code Explorer view with guided settings creation, inspection before workflow I/O, interpreter/profile selection, diagnostics, read-only previews and confirmed generation. Existing-project patches and automatic environment integration remain future work. |
| Explicit orchestration preparation | Separate API/CLI previews declared calls against observed functions and can publish an unchanged package copy plus a synthesized forwarding adapter. Original facts and proposal facts remain distinct; persistent I/O/artifact policy stays undefined. This is an unreviewed integration proposal, not automatic entrypoint discovery or complete real-project conversion. |
| Raw file-reference inputs | Opt-in workflow schema 1.4+ hashes/copies declared primary files and up to 16 sibling sidecars, then supplies path strings to unchanged application loaders. A 256 MiB total budget and contained regular-file checks apply. Plans/manifests distinguish raw-byte evidence from unverified domain semantics. Generated file-fixture regressions and application artifacts remain future work. |
| Memory-only final results | Workflow schema 1.5 explicitly retains a named final object in an assign-mode memory dataset, preserving its runtime type/reference identity in the same process. JSON outputs remain available. No durable storage, inferred type validation, typed generated comparators, cross-process guarantee or artifact policy is supplied. |
| Declared runtime artifact destinations | Opt-in schema 1.6 binds up to eight new artifacts/<run_name> destinations to exact flat-parameter fields and their single consuming calls. The registered pipeline checks runtime values, project marker and absence before the owner. Application writes/exceptions/partial files remain owned; no reservation, cleanup, retry, effect sandbox or concurrency lock is supplied. |
| Application distribution declarations | Schema 1.7 captures an explicitly selected pyproject, static requirements/extras/scripts and selected build/provenance files. Generation stages the original project under application/ for separate installation and links its exact distribution requirement. Plans/manifests use schema 1.6 with captured hashes and not_run build/resolution statuses. Trusted standard/editable-wheel installation, delivered regressions and Kedro CLI checks reuse locked development dependencies. Actual dependency resolution and real-project installation require environment-specific evidence. |
| Application orchestration preparation | Separate preparation schema 1.1 captures original application metadata and selected project files, preserves its pyproject-relative package layout and adds the proposed adapter. Its manifest exposes original distribution facts and prepared paths with pending review. The copy can feed explicit workflow schema 1.7 conversion. Synthetic standard/editable-wheel installation tests exercise metadata, delivered tests and Kedro CLI after preparation. |
| Workflow provenance capture | Application-aware generation publishes byte inventories. A separate API/CLI binds explicit original Git, source-copy identities, verified listed publication files and selected-interpreter distribution metadata in a new report. Prepared adapters are recomputed against original source. Review and benchmark status remain pending. Files added after generation and runtime import/result semantics require separate evidence. |
| Scoped real validation trial | The user validated the private frozen worksheet and explicitly authorized the naive/one_step validation pair. Both original-function and registered-Kedro invocations completed once and matched every implemented prediction/metric/metadata check, with 18 expected artifacts each and protected postflight identities intact. Detailed outputs remain private. This establishes one frozen-case comparison; visual figure equivalence, scientific quality thresholds, final-test scoring and broader runtime/generation contracts remain outside its evidence. No runtime API or generated typed tests are added. |

Generation itself does not verify dependency installation, full DAG semantics or runtime behavior.
The [explicit bootstrap check](../reference/generated-workflow-tests.md#fresh-environment-bootstrap)
is separate, limited to the trusted functional/procedural examples and records resolved runtime versions. Its six variants include source-free wheel execution, fixed procedural CLI observations and a deliberate prediction mutation; this is not arbitrary-project installation support.
Parent directories can remain after a failure; concurrent filesystem edits
and abrupt termination are outside the writer's guarantees. See the
[architecture](../reference/architecture.md#filesystem-writing) and
[delivery priorities](roadmap.md#product-delivery-priorities). The original `ready` conversion-report
label means no blocking plan diagnostics; it is not a consolidated validation or release status.

See [functional inspection](../reference/functional-blocks.md) for the first E2 subset.
Its `complete` and structural fingerprint describe static inspection only, without execution,
behavioral proof or generation eligibility. The separate [workflow adapter](../reference/functional-workflows.md)
requires stricter entrypoint/I/O contracts and records per-statement module destinations.
Existing notebook conversion remains separate. Paired tests are bounded evidence, not a
general runtime guarantee. Fresh installation has a separate fixture-bound bootstrap check.

The [real-workflow setup guide](../guides/real-workflow-setup.md) now documents a concrete
candidate-parameter slice with paired synthetic examples, real Kedro checks and shipped tests.
The integration snapshots below retain the limits recorded at each delivery stage. The current
scoped trial is summarized in the capability table above; earlier preparation-time pending/not_run
reports were preserved rather than rewritten after subsequent installation or execution.
The inspected source case has independent loaders, a typed protocol/result and runner-owned
artifact writes. Its in-memory proposal now plans three calls with one ordering edge under schema
1.2. Explicit schema 1.3 package capture now inventories the existing source read-only, but its
selected module has no orchestration entrypoint and correctly blocks planning. No entrypoint
is injected into captured source. Application declarations are now captured read-only through
schema 1.7. Actual installation, scientific/runtime expectations and review of the proposed
orchestration and artifact choices remain outstanding. Data/protocol runtime verification and
benchmark execution require separately scoped evidence. Paired synthetic joins
exercise SequentialRunner, ThreadRunner, call/exception traces, identity and delivered tests.

Separate explicit preparation now previews those three declared real calls with unchanged
source hashes. It publishes no real package copy and executes no application code. Synthetic
prepared adapters preserve object identity, call/exception order, and can pass subsequent
Kedro/shipped tests when JSON I/O and expectations are supplied explicitly. Prepared adapters
require explicit file/result/artifact settings and application selection for subsequent conversion.

The current real-source declaration check captures its static name/version, six requirements,
two optional dependency groups, console-script declaration and three project files. The existing
23-file source inventory and raw input hashes match the earlier capture. Original planning still
reports `Configured entrypoint was not found`. Its private report records unreviewed status,
`not_run` execution/build/resolution and pending scientific expectations. Human pilot review
remains pending.

With explicit user authorization, a private application review copy now retains the selected
original source plus its proposed adapter, plans three calls with one ordering edge and generates
through workflow schema 1.7. Both resulting local distributions install in a dedicated environment.
Their editable metadata and all 61 installed dependencies pass validation. The original source
remains the observation baseline, while the saved adapter belongs to the prepared proposal.
Separately authorized read-only checks now load the original dataset/protocol types, verify matching
fingerprint/version/asset and inspect the three registered nodes. Installed versions and the copied
lockfile hash resolve through application provenance. The initial NumPy 2.5.5 binary was refused by
Windows application control. Compatible versions already used by the engine tests enable these
checks with NumPy 2.5.2, SciPy 1.18.0 and scikit-learn 1.9.0. Application Git provenance reports the
containing execution workspace's commit. The new explicit workflow provenance report records the
original source commit and ambient execution commit in separate fields, binding 29 original files
to 50 published files and observing 61 installed distributions in the private real capture.
Scientific expectations and benchmark execution were pending at that capture. The later
user-reviewed/authorized validation pair now supplies its separately linked scoped runtime evidence.

The first file-reference input slice is now implemented and exercised on synthetic text/metadata
and protocol files. A private real-input inventory captures two bundles/three files read-only;
it establishes neither domain compatibility nor execution consent. Durable typed results, broader
artifact contracts, actual dependency installation and scientific review remain outstanding.

The memory-only result slice now removes the forced JSON boundary for explicitly selected final
objects. Synthetic default/custom profiles and sequential/threaded runs retain exact result and
internal domain identities, while fresh catalogs have no stored result. A private real declaration
validates this mode without adopting its proposed orchestration or executing the application.
Durable results, broader runtime effects, dependency installation and scientific expectations remain open.

The initial runtime-artifact slice now preserves application-owned directory creation/writes
under an explicit generated policy. Synthetic JSON/raw-file input pipelines exercise default/
custom profiles, sequential/threaded order and typed results, including drift, existing targets
and partial failure without retry/cleanup. A private real declaration remains unreviewed and
unexecuted; the missing original entrypoint, dependency installation and scientific review still block a
complete real-project claim. Broader artifact layouts and durable serializers remain future work.

See [local operations](../reference/local-operations.md) for the first E4 slice. Settings anchor
the declared working root to the configuration file, constrain source/configuration/input/output
paths to that root, and retain the separate workflow/profile/expectation schemas. Generation
recomputes current inputs and uses the shared staging writer. A preview is neither runtime
evidence nor an authenticated apply token. The [VS Code guide](../guides/vscode-extension.md)
describes the first interface composing these operations and its installation/runtime boundaries.

See [source accounting](../reference/source-accounting.md) for the exact initial guard. It
rejects omissions instead of automatically repairing them, preserves fully accounted plan bytes
and leaves low-level planners as proposals. Direct generation can bind supplied `source_facts`.
The first rewrite of a catalog-backed variable now becomes a node with a distinct dataset version;
resolved output-name collisions fail before publication. Windows rename refusals are retried at
most three times with destination rechecks; no model or code execution is retried.

The [profile guide](../guides/kedro-profiles.md) documents CLI/API use and strict compatibility.
Default/custom tests preserve task AST bodies, dataset/parameter identities and the complete
draft pilot's observable outputs with real CSV loading. This does not change its pending human
review or establish arbitrary-notebook coverage. No common project specification or new backend
is introduced by the naming/organization slice.

A [draft complete-notebook pilot](../evaluation/synthetic-notebook-pilot.md) now checks a
seeded simulation and real local CSV catalog loading through nine generated nodes, with
explicit intermediate/output expectations and six negative controls. Independent human review
is pending; this is deterministic development evidence, not a whole-notebook LLM measurement.
Its test-only CSV connector changes the locked pandas runtime, as recorded in the pilot report.
The [human review worksheet](../evaluation/synthetic-pilot-review.md) and
[whole-notebook experiment proposal](../evaluation/whole-notebook-experiment.md) are now documented.
They do not approve the fixture, implement a live runner or measure a model; the proposed first
experiment holds source interpretation and task boundaries fixed to evaluate code proposals.
An [offline static batch API](../evaluation/offline-notebook-body-batch.md) now prepares and
validates all recorded bodies without provider or execution I/O. Trusted fixed bodies match the
complete pilot in tests; live measurement remains pending.
The [draft source-binding wrapper](../evaluation/notebook-source-binding.md) now rechecks exact
local file identities and deterministic reconstruction before response validation. It preserves
pending review and adds neither approval, artifact persistence nor live execution.
A separate [draft capture API](../evaluation/notebook-body-capture.md) now persists that binding,
request reservations and raw outcomes, verifies missing/unfinished inventory, and replays static
validation offline. It does not contact a provider, execute proposals or approve the draft.
A separate [draft pipeline worker](../evaluation/notebook-pipeline-worker.md) now requires renewed
execution consent, copies verified source bytes into a private evaluation project, runs the complete
DAG in a fresh process and returns typed JSON observations for explicit comparison. Trusted fixtures
match seventeen observables against the notebook and hand expectations; no model accuracy, human
approval or OS sandbox is claimed.
A separate [draft artifact API](../evaluation/notebook-pipeline-artifacts.md) now publishes complete
execution/comparison evidence exclusively, records selected local runtime controls before/after,
inspects reports without execution and requires compatible controls plus renewed consent for replay.
Unknown identities and observed drift block replay. A separate [human review evidence API](../evaluation/notebook-human-review.md)
now prepares unchecked requests, binds externally supplied declarations/proof bytes to the complete
reference and validates explicit operator-accepted wrappers. It authenticates neither identity nor
independence; the actual fixture still has no recorded independent human approval.
A separate [draft execution ledger](../evaluation/notebook-execution-ledger.md) now freezes one
capture/observation/expectation/configuration setup, reserves every attempt before worker I/O and
counts unfinished, rejected, failed and matched attempts without dropping reservations. It is
offline local accounting, not an authenticated log or live campaign collector. A separate
[metadata-only Ollama controls API](../evaluation/notebook-ollama-controls.md) now preserves five
server responses, selected model identities and requested/advertised settings, with offline
reconstruction and identity-drift checks. Effective inference settings remain unknown; tests use
only synthetic responses. An [offline campaign envelope](../evaluation/notebook-campaign-preflight.md)
now binds externally reviewed reference evidence, supplied model controls, exact proposed chat
bodies and budgets to an exclusive all-slot capture. Reinspection rechecks source/review evidence;
missing, unfinished and failed requests remain visible. No requests are dispatched or workers run.
Actual review, operator-selected samples and consent-gated linked live collection remain outstanding.

The deterministic V1 pipeline is operational for the supported notebook subset. It can analyze a notebook, build and validate a reviewable conversion plan, render a Markdown report, and generate a minimal Kedro project whose observable outputs are checked against reference notebooks.

Development is now moving from the deterministic foundation toward V2 hybrid semantic planning and broader notebook coverage. The deterministic path will remain available as the default and as the fallback for every future provider integration.

The [node code generation API](../reference/node-code-contract.md) provides versioned task requests,
strict JSON responses, a fake provider for offline tests, and an opt-in local Ollama code provider
with a versioned fidelity prompt. Function signatures, imports, global references, and returns
are statically validated, with versioned guards against changed or missing assertion blocks and
incorrect parameter substitutions. All node bodies, with or without parameters, must preserve the
source AST except for the exact planned substitutions and the required terminal return. Deleted,
added or rewritten instructions are rejected, even for potentially equivalent refactorings.
A [node code benchmark](../evaluation/node-code-benchmark.md) measures acceptance,
V1 function AST matches, missing parameter reads, failures and latency over 26 tasks in four
reviewed notebooks. Accepted proposals are never written into generated projects automatically.
An explicit evaluation API can execute them after static validation and caller consent;
behavioral results remain distinct from static benchmark scores.

An [independent node-code corpus](../evaluation/node-code-evaluation-corpus.md) now contains eight notebook
tasks with hand-authored references and seventeen known-invalid proposals. The expanded `v2`
dataset preserves the four-case `v1` baseline and adds aggregation, joins, categorical encoding and
calendar features. It measures compilation,
static validation, AST fidelity, detected errors and false rejections without using the V1 generator
as ground truth or calling a model. This remains a small synthetic validator corpus, not an accuracy
claim or behavioral-equivalence result.

A versioned [behavioral comparison contract](../reference/behavioral-comparison-contract.md) now links seventeen
reviewed runtime scenarios to that independent corpus. It represents finite scalars, nested JSON,
typed arrays and tables, plus exact, numeric, array and table comparison policies or expected
exceptions. Approved reference functions now run in isolated Python subprocesses with temporary
working directories, filtered environments, timeouts and bounded transport. Deterministic
comparators produce per-output diagnostics and aggregate reports; all seventeen reference scenarios
match their reviewed expectations. Statically valid proposals can now be executed through an
explicit opt-in subprocess path and compared with an auditable response hash. This is fault
containment rather than an OS sandbox. A
[behavioral code benchmark](../evaluation/behavioral-code-benchmark.md) now measures real provider outputs
without dropping rejected nodes. The first local `qwen3:8b` run accepted 2/4 nodes and matched 3/5
reviewed scenarios end to end; this small single run is not a general accuracy claim. Versioned
benchmark artifacts now preserve raw responses, model and runtime provenance, configuration and
integrity hashes. They can be replayed without Ollama and compared for static, behavioral and
latency regressions through the CLI. A three-run `qwen3:8b` baseline reproduced the same 2/4 static
acceptance and 3/5 end-to-end matches every time; the corpus is still too small for a general
accuracy claim.
The measured 60% result applies to the frozen `v1` dataset. Three unchanged `qwen3:8b` runs on the
expanded `v2` dataset each accepted 6/8 nodes (75%) and matched 15/17 scenarios end to end (88.24%);
an offline replay reproduced the same outcomes. All four new tasks passed all twelve linked
scenarios, while the same two original nodes remained statically rejected. The higher percentage
reflects the added passing cases, not a model improvement; these synthetic task-cell measurements
do not establish full-notebook conversion accuracy.

A [controlled local code-model comparison](../experiments/local-code-model-comparison.md) kept the same
`v2` inputs, prompt and validator. Three `qwen2.5-coder:7b` runs and an offline replay each accepted
7/8 nodes and matched 16/17 scenarios (94.12%). The split node improved without observed regressions;
the source-expression omission remained rejected. This is a pilot-model signal, not a general
accuracy claim, a fine-tuned model or an automatic change to conversion defaults.

A later [statement-retention prompt experiment](../experiments/node-code-statement-retention.md) retained the
omitted metric expression but regressed other tasks on both models. The `v5` candidate was rejected;
active prompts remain default `v1` and opt-in `v4`, with the strict validator unchanged. Current
measured `v4` results therefore remain 15/17 for `qwen3:8b` and 16/17 for `qwen2.5-coder:7b`.

A separate [node body contract](../reference/node-body-contract.md) now provides an offline Python API
for proposing only body statements. Deterministic AST assembly supplies the exact signature,
necessary permitted imports and terminal return, then applies the unchanged strict validator.
It does not repair omissions or execute proposals. All eight approved reference bodies assemble
correctly and match seventeen scenarios with explicit test consent; this is not a model-accuracy
measurement. An opt-in [body-only Ollama provider](../guides/ollama-node-body.md) now exposes
`request_node_body`, with mandatory parameter evidence, strict assembly and exact raw-response
provenance. A separate [body-only benchmark/replay API and CLI](../evaluation/node-body-benchmark.md) archives
all proposals and replays their raw bodies without Ollama on an integrity-bound corpus.
Approved-reference benchmark and replay match all seventeen scenarios; this does not establish
live model accuracy. `behavioral-benchmark run|replay|compare --proposal-format node-body`
explicitly selects body artifacts; comparison checks corpus/source and execution compatibility,
retains rejected denominators and does not treat replay as live latency.
[Three live body-only runs per model and their offline replays](../experiments/node-body-local-measurements.md)
now reproduce 7/8 accepted nodes and 16/17 matches for `qwen3:8b`, and 8/8 and 17/17 for
`qwen2.5-coder:7b`. The former systematically misses one parameter substitution; the latter passes
this small synthetic development corpus, not arbitrary notebooks. Fresh independent tasks remain
necessary. A [corpus-bound format comparison](../evaluation/generation-format-comparison.md) now archives
complete full-code corpus evidence with `--proposal-format bound-full-code` and compares it to
body mode using `behavioral-benchmark compare-formats`. Exact corpus/runtime controls are required;
legacy measurements cannot be upgraded retroactively and used a different Ollama version.
Conversion defaults are unchanged.

A separate [`v3` corpus](../evaluation/fresh-node-corpus-v3.md) adds tasks beyond the earlier development cases:
four disjoint task contracts, twelve scenarios and eight negative controls for imported helpers,
Unicode normalization, branching, stateful loops and multiple outputs.
[Twelve complete same-runtime model runs and their replays](../experiments/fresh-v3-format-measurements.md)
now show 4/4 nodes and 12/12 matches for `qwen3:8b` in both formats and for
`qwen2.5-coder:7b` in body mode. The code model's full-code path consistently omits an assertion,
is rejected before execution and retains 3/4 nodes and 9/12 matches. The report preserves an
initial Windows infrastructure interruption, exact evidence and small-sample limits.
This is not whole-notebook accuracy; prompts, validation and conversion defaults are unchanged.

The [behavioral executor](../evaluation/behavioral-code-benchmark.md#local-run) now bounds Windows
permission-error cleanup retries and logs persistent failures without discarding worker outcomes.
This does not retry model calls or execution. Optional [durable response capture](../guides/response-capture.md)
now publishes raw outcomes before validation/execution with `--capture-dir`, exposes `capture-info`,
and recovers complete captures without Ollama using `behavioral-benchmark recover`. Partial evidence
cannot masquerade as a completed benchmark. Independent review of the draft whole-notebook
pilot remains the next gate before a model-assisted project experiment.

An opt-in provider mode supplies [exact parameter substitutions](../reference/node-parameter-evidence.md):
original expressions, literal types, source ranges and corresponding function arguments derived
from V1 rules. Ambiguous mappings fail before model I/O in this experimental mode. The static validator
independently checks these substitutions for every provider; it does not prove runtime equivalence.

The initial deterministic analysis contract is documented in [docs/reference/mvp-contract.md](../reference/mvp-contract.md), and its interchange model is defined in [docs/reference/notebook-facts-schema.md](../reference/notebook-facts-schema.md).

The first reference fixture runs a deterministic Iris classification workflow. It provides a known-good baseline whose predictions and accuracy can later be compared with the generated Kedro pipeline.

The planned module boundaries and test strategy are described in [docs/reference/architecture.md](../reference/architecture.md). Supported runtimes and library-support levels are defined in [docs/reference/compatibility.md](../reference/compatibility.md).

The first versioned IR is implemented as immutable Python models with deterministic dictionary and JSON round trips:

```python
json_text = facts.to_json()
restored = NotebookFacts.from_json(json_text)
```

The notebook loader now validates local Jupyter notebooks, rejects unsupported formats and non-Python notebooks with stable diagnostic codes, and returns normalized source cells without executing or analyzing notebook code.

The analyzer extracts imports, top-level statements, reads, writes, calls, and blocking syntax diagnostics from loaded notebooks. It resolves cross-cell dependencies by linking reads to the most recent earlier data definition.

The package now exposes a public analysis entrypoint that loads a notebook path and returns deterministic `NotebookFacts`:

```python
from notebook_to_kedro import analyze_notebook_path

facts = analyze_notebook_path("notebooks/model.ipynb")
```

It also exposes a planning entrypoint that proposes Kedro-oriented task candidates without writing
project files. Deterministic planning is the default:

```python
from notebook_to_kedro import plan_notebook_path

plan = plan_notebook_path("notebooks/model.ipynb")
```

Hybrid planning must be selected explicitly and requires a downloaded local Ollama model:

```python
from notebook_to_kedro import PlannerMode, plan_notebook_path

plan = plan_notebook_path(
    "notebooks/model.ipynb",
    planner=PlannerMode.HYBRID,
    ollama_model="your-local-model",
)
```

`create_semantic_planner` can be used separately when an application wants to construct and reuse
a planner. A custom object implementing `SemanticPlanner` can still be injected directly.

The package can render a deterministic Markdown report from a plan so reviewers can inspect the proposed nodes, catalog datasets, parameters, and blocking diagnostics before generation:

```python
from notebook_to_kedro import render_conversion_report

report = render_conversion_report(plan)
```

Plans can also be validated explicitly before generation:

```python
from notebook_to_kedro import validate_conversion_plan

validate_conversion_plan(plan)
```

The same static review flow is available from the command line:

```bash
notebook-to-kedro plan notebooks/model.ipynb
```

After reviewing the plan, the CLI can generate the minimal Kedro project:

```bash
notebook-to-kedro generate notebooks/model.ipynb generated/model_project
```

Expected notebook loading and generation failures are reported as concise CLI errors on stderr with a non-zero exit code.

The first Kedro generator writes an importable minimal project skeleton from a `ConversionPlan`:

```python
from notebook_to_kedro import generate_kedro_project

generate_kedro_project(plan, "generated/model_project")
```

The end-to-end suite now executes the generated Kedro pipeline for the reference Iris notebook and compares its final accuracy with the notebook output.

The planner recognizes simple `pd.read_csv("...")` assignments as catalog inputs. The generator writes a minimal `conf/base/catalog.yml` for those CSV-backed datasets and copies the source CSV into the generated project's `data/01_raw/` directory.

The planner also extracts selected literal scikit-learn parameters, and the generator writes `conf/base/parameters.yml` while wiring nodes with Kedro `params:` inputs.

Generated node names are now deterministic but reviewable: the planner uses nearby Markdown headings when available and falls back to simple source patterns such as `split_data`, `train_model`, `predict`, and `evaluate_model`.

The supported scikit-learn workflow now includes a simple `StandardScaler` preprocessing step using `fit_transform` and `transform`, with literal `with_mean` and `with_std` parameters extracted into Kedro configuration.

The planner recognizes simple pandas preprocessing steps such as `dropna`, `fillna`, and `assign` when they rewrite a dataframe variable, producing reviewable node names like `clean_data`, `impute_missing_values`, and `engineer_features`.

The planner also extracts selected literal pandas preprocessing parameters into Kedro configuration, including `fillna(value=...)`, positional `fillna({...})`, and `drop(columns=[...])`.

The planner also emits conversion diagnostics for review risks such as fallback names, inherited cell diagnostics, unresolved external inputs, and tasks without data outputs. These diagnostics are visible in the Markdown report and do not block generation unless the plan itself has blocking diagnostics.

Progress and architectural decisions are recorded chronologically in [JOURNAL.md](../../JOURNAL.md).
