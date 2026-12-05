# VS Code extension

[Documentation index](../README.md)

Notebook settings can opt into [explicit dataset types](../reference/node-types.md) with a
root-contained `node_types` contract path. Select the credit example's `project-typed.json`
and use Preview Generated Files to inspect DataFrame/model annotations and `node-types.json`.
This uses the existing engine/configuration bridge; the setup wizard does not author type
declarations. Inspect Source remains source-only, and annotations do not certify runtime values.

For prepared class enforcement, select the credit example's `project-checked.json` instead.
Preview shows the generated `_node_type_validation.py`, decorators and runtime policy in
`node-types.json`. Generating still runs no model. A later explicit Kedro run enforces declared
classes; source assertions and schema/value/fitted-state limitations remain separate.

Select `project-schema-checked.json` to preview bounded DataFrame column/dtype declarations
and the composed helper. This uses notebook type schema 1.1 and the same runtime switch;
the wizard still does not infer or author schemas. The separate schema regression file records
an earlier empty-CSV metadata failure while original example oracles remain unchanged.

Status: first desktop prototype implemented on 2026-11-14. The Explorer's **Notebook to Kedro**
view selects a local configuration and Python interpreter, displays inspection diagnostics,
opens file previews and generates into a new project folder.

## Install and start

Build the engine environment from the repository with `uv sync --locked`, or install its
wheel into a Python 3.11/3.12/3.13 environment. Build the extension with Node 22+ and npm:

```bash
cd extensions/vscode
npm ci
npm run package
```

Install the VSIX from the paired GitHub Release, or the version-matched VSIX built in
`generated/`, using **Extensions: Install from VSIX**.
The initial extension targets desktop VS Code 1.145+. Open Explorer's **Notebook to Kedro**
view and choose the Python executable containing the engine. **Create Project Configuration**
provides guided setup, and **Choose Project Configuration** opens an existing JSON file.
The command palette exposes the same actions under **Notebook to Kedro**.
Folder settings store the interpreter choice when the configuration belongs to a workspace
folder. User settings are used otherwise. The selected configuration is remembered per workspace.

The repository's [functional example](../../examples/local_operations/functional.json) and
[notebook example](../../examples/local_operations/notebook.json) are ready to use. **Edit Project
Configuration** opens the normal JSON editor for source, profile, I/O and expectation settings.
The [local operations contract](../reference/local-operations.md) defines those authoritative fields.

### First conversion on Windows

1. Download the wheel and VSIX from the [paired GitHub Release](https://github.com/MipeyV/notebook-to-kedro/releases/tag/v0.3.0).
   In PowerShell, open the download directory and check that `python --version` reports Python
   3.11, 3.12 or 3.13. Install the engine into a dedicated environment:

   ```powershell
   python -m venv .ntk-engine
   .\.ntk-engine\Scripts\python.exe -m pip install .\notebook_to_kedro-0.3.0-py3-none-any.whl
   .\.ntk-engine\Scripts\python.exe -I -m notebook_to_kedro.cli --help
   ```

2. In VS Code, use **Extensions: Install from VSIX** and select `notebook-to-kedro-0.4.1.vsix`.
   Extract the release's **Source code (zip)** and open its `examples/procedural_regression` folder
   as a local workspace. This trusted synthetic example includes the notebook, CSV inputs,
   `project.json`, and five supplied test cases.
3. In the **Notebook to Kedro** view, use **Choose Python Interpreter** and pick the engine
   environment's `.ntk-engine\Scripts\python.exe` in the download directory. Use **Choose Project
   Configuration** and pick the example's `project.json`. Then run **Inspect Source** and **Preview
   Generated Files**. Review the diagnostics, proposed pipeline and catalog, and any extracted
   parameters.
4. Run **Generate Kedro Project**, choose a new `generated/first-project` directory inside the
   example workspace, and confirm the destination. The source notebook and CSVs remain intact.
5. To execute this trusted example, open a PowerShell terminal in the generated project root and
   install it and its test extra into a separate runtime environment:

   ```powershell
   python -m venv .runtime
   .\.runtime\Scripts\python.exe -m pip install ".[test]"
   .\.runtime\Scripts\python.exe -I -m pytest
   .\.runtime\Scripts\python.exe -I -m kedro run
   ```

   If pytest reports a permissions error in the system temporary directory, retry with
   `--basetemp .pytest-first-run` using a new directory under the generated project.

For your own saved notebook, use **Create Project Configuration** to choose the local folder and
source. Inspect diagnostics before generation. A blocked plan includes source references for review.
If the engine cannot start, confirm the Python path still exists and run the `--help` check above
with the interpreter selected in VS Code. If it reports a missing `notebook_to_kedro` module,
install the paired wheel using that exact Python or reselect the environment containing it.

## Create a configuration

The assistant asks for the project folder, saved source, package name and optional profile.
Notebook inputs offer procedural or functional interpretation. A Python script selects the
functional path. Source/profile/expectation paths stay relative to the chosen project root.

For functional inputs, **Inspect functions first** allows static inspection before workflow
I/O is defined. Choose an existing workflow I/O file when those boundaries are available.
Planning and generation require that file. Optional regression expectations keep their
existing explicit-oracle contract. The assistant preserves missing expectations as gaps.

Choose a new JSON filename to finish. A temporary settings file is checked through the Python
configuration loader and source inspector before the destination is created exclusively.
Canceling a dialog creates no project settings. Existing files are preserved. The created file
is selected and opened, and static diagnostics appear even for blocked source. The selected
interpreter is applied to the new configuration's VS Code settings scope. Source files retain
their saved contents. Inspection validates source and local settings. Referenced workflow,
profile and expectation contents are checked by the existing planning/generation loaders.

Use an engine built from this revision for inspection without workflow I/O. Existing fully
configured operations keep their schema 1.0 behavior. Settings stay editable in the JSON editor.

## Inspect, preview and generate

**Inspect source** displays the engine's static status and diagnostics. **Open operation report**
shows the complete JSON facts. A blocked inspection retains its diagnostic information.

**Preview files** displays the actual generated file inventory and **Files to copy**. Selecting a
file opens a read-only virtual document containing its exact proposed bytes. Reports and
previews remain in memory, and source files retain their saved contents.

With an engine from this revision and an explicit schema 1.3 workflow configuration, copied
files also include the declared local Python package and its resources. The engine preserves
original import names and records the package inventory in the plan. This is not automatic
project/dependency discovery; select the existing package-aware workflow JSON through setup
or settings. Source-only inspection remains independent of its package context.

An engine from this revision also accepts schema 1.4 file-reference inputs with explicit sibling
sidecars. The same Files to copy tree lists their actual staged destinations and the operation
report retains raw-byte identities. Select the existing workflow JSON through setup/settings;
the UI does not infer loaders or sidecars. These inputs do not yet support the JSON regression
expectation contract. Local-operation schema and extension runtime behavior stay unchanged.

Schema 1.5 can explicitly choose a memory-only final result. Its preview/report shows
`result_boundary` and the memory catalog entry without running a pipeline or serializing an
application object into the interface. This does not persist results after a process ends.

Schema 1.6 artifact declarations are visible through the same preview/report controls, including
the runtime policy marker and owning-call bindings. Preview/generation creates no runtime
artifact directory and invokes no application writer. Select an existing schema 1.6 workflow
configuration with an engine from this revision; extension runtime/protocol behavior is unchanged.

**Generate project** refreshes the plan, asks for a destination inside the declared project
root and displays an explicit destination confirmation. Canceling that confirmation leaves
the destination absent. Confirming invokes the current Python generation operation, which
recomputes saved inputs and publishes through the shared staging writer. Existing targets
produce the engine's no-overwrite error. The returned file inventory opens the generated files.

Save source/configuration edits before using the operations. A preview records a particular
inspection, and generation reads current saved files. A review-hash-bound apply contract
remains future work. Engine output records errors and import/schema problems in the selected
Python environment. Install/update the engine there when its CLI is unavailable.

After the first successful generation or blocked source inspection, the development extension
offers to open a public GitHub feedback form once per VS Code profile. **Open Public Feedback
Form** is also available in the Command Palette. Opening it sends a fixed link to the browser.
The tester decides what to submit, without automatic attachment of the notebook, paths, data or
logs. Use general descriptions when posting a public response.

## Conversion and validation summary

Version 0.3.0 adds **Open Conversion and Validation Summary** and **Import Execution Report**.
The Explorer view also displays the last recorded conversion and its validation scope. The
summary opens as a read-only Markdown document; the original complete JSON operation report
remains available. It presents existing engine fields rather than defining conversion rules.

Since 0.3.1, choosing a configuration reveals the Explorer view with explicit selection feedback.
Inspect, Preview and confirmed generation automatically open their summary. This also applies
without an open folder: successful commands no longer leave results in a hidden panel. UI
display errors retain completed operation/publication status and report a separate warning.

Inspection exposes source diagnostics. Preview shows proposed file/copy counts and the existing
regression-coverage/model-output/node-types declarations. After generation, the summary reads those three
named reports from the published project instead of reusing an earlier preview. Missing
expectations remain visible, including boolean functional-workflow gaps. Installation, project
execution, tests and reload remain unverified by this static extension workflow. A missing or
unreadable summary artifact does not turn completed generation into a publication failure.

Version 0.3.2 adds **Declared dataset types and schemas** in both the Explorer and summary.
It presents the existing `node-types.json` report: source hash/declaration version, dataset
classes, untyped datasets and, for schema 1.1, ordered columns/dtypes, extra-column policies
and declared DataFrames without schemas. Runtime policies distinguish declarations only from
prepared class/metadata checks and list their task IDs. Validation stays **Not run**, even
when an unrelated imported execution report reports success. Row values, indexes, null counts
and fitted state remain outside this contract. Missing reports are unavailable, not zero gaps;
invalid/unsupported report shapes or statuses are unavailable without hiding other reports.
The extension neither authors schemas nor duplicates the engine's conversion/validation rules.
Select `examples/nested_financial/credit_pipeline/project-schema-checked.json`, then Preview
to review the two authored schemas and their coverage gaps. Inspection alone emits no type report.

Session timings measure each engine process, including Python startup and I/O, with observed
success/blocked/failure/cancellation outcomes. Failed process diagnostics are retained. These
are distinct from the engine's run_local_operation_only ledger measurements and from human
work. They live in memory and reset on configuration/interpreter selection or a newly created
configuration. Source-file edits do not refresh snapshots; rerun Inspect/Preview as needed.

To view the [financial journey](../evaluation/nested-financial-models.md#measured-installation-journeys),
select a case/profile's `evidence.json`, such as
`generated/financial-journey/credit_pipeline-default/evidence.json`. The aggregate
journey-summary.json, arbitrary JUnit reports and private real-project trial formats are not
supported imports. This first reader accepts only the two fixed financial cases and their
existing schema 1.0 declarations. It does not execute any report commands or follow log paths.
Inputs must be bounded regular UTF-8 JSON files: 8 MiB for selected evidence and 1 MiB per
generated summary artifact. Reads remain bounded if a file grows during the read.

The imported run appears separately with its case/profile, source hash, import timestamp,
snapshot SHA-256 and **reported** outcome. Inconsistent statuses, exit codes, duplicate stages,
incomplete success declarations and invalid timings are rejected. Failure/interruption and
partial reports retain missing measurements. A failed import preserves the previous result
and imported snapshot. Selecting a different configuration/interpreter clears that snapshot.

Imported installation/test/CLI/reload durations are nested within case elapsed time and are
not added to it. Training alone remains unmeasured because the existing report includes it
within tests/CLI execution. Human effort and savings remain unmeasured. Import does not verify
current source/configuration/artifact identity, authenticate execution or scientific review,
or promote this conversion to validated. Source-derived prediction probes and their limits
remain explicit. Existing pilot/provider/execution consent contracts are unchanged.

## Runtime and verification

Version 0.4.0 adds the separately authorized **Validate Generated Notebook Project** command.
Choose a generated notebook with supplied tests, an existing runtime Python, a worker timeout
and a new attempt directory. Review the read-only snapshot and confirm **Run tests** explicitly.
The engine checks the review identity again, copies only the current renderer inventory and
runs its fixed suite. Tests can train models/write files; the copy is not a security sandbox.
No dependencies are installed. Functional and arbitrary-project execution are not supported.

Cancellation requests graceful engine supervision cleanup, retaining terminal evidence when
the client remains connected. The summary displays outcome, counts, runtime-phase durations,
identity checks and attempt location separately from static declarations and imported reports.
**Open Generated Validation Log** opens retained output read-only. A timeout, failure, missing
dependency or canceled run stays visible; source/oracle gaps and original not_run manifests stay
unchanged. See the [runtime contract](../reference/generated-project-validation.md) for identity,
budget, environment, cleanup and evidence limitations. The static protocol described below is unchanged.

The TypeScript extension starts the selected Python executable with isolated imports and
separate argument values using `execFile`. CLI schema 1.0 results are checked before display,
including status/exit-code agreement, relative file paths and preview content hashes. Each
process has a 120-second timeout and 64 MiB response limit. Inspection/preview can be canceled.
Commands are serialized, configuration/interpreter changes clear old results, and extension
disposal interrupts an active engine process. Interrupted generation can require checking
the destination before retrying because publication may already have completed.

VS Code Workspace Trust governs activation, and this prototype uses local file workspaces.
The Python engine owns source interpretation, profiles, rendering and publication. The
extension's inspect/preview/generate processes perform static operations and project generation.
Installing dependencies remains separate; the new validation command runs project tests only
after explicit review and confirmation.

```bash
cd extensions/vscode
npm ci
npm run format:check
npm test
npm run test:host
npm run package
```

For host tests, set `NTK_TEST_PYTHON` to an absolute engine interpreter path. The runner uses
pinned VS Code 1.145.3 with private fixture/workspace, user-data and extension directories.
`VSCODE_EXECUTABLE_PATH` optionally selects an installed executable. Default testing downloads
an isolated archive. Host tests exercise actual extension activation/commands, read-only user
typing, cancellation before generation, confirmed generation, procedural notebook inspection,
preview and blocked diagnostics. They also exercise summary typing protection, generation with
unreadable report artifacts, invalid-import preservation, separate execution declarations and
failed-process timing reset. Protocol/presentation tests cover malformed/schema-incompatible responses,
type/schema declaration modes, schema gaps and false passing statuses. Host checks also preview
the credit example's annotation/class/schema settings and read its published type report, including
a report read failure that preserves generation success. These are static operations; no model is run.
Other protocol tests cover exit codes, traversal, content drift and argument separation.
CI runs host checks under Xvfb
with locked Node tooling and locked core-only Python dependencies, then packages a VSIX artifact.

`NTK_TEST_EMPTY_WINDOW=1` repeats host assertions without a workspace folder. The optional
`NTK_TEST_EXTENSION_PATH` selects an installed/extracted package: the runner copies its release
files and the compiled tests into one private extension root so VS Code supplies the same API
context to both. It does not modify the installed package. CI checks folder and folderless modes.

The initial setup assistant creates project settings and selects existing profile/I/O files.
Authoring business-specific I/O mappings, automatic Python-extension environment integration,
remote-workspace validation, Marketplace
publication, requirements generation and existing-project patching have their own later scope.
