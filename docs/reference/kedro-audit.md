# Read-only Kedro pipeline audit

[Documentation index](../README.md)

Inspect one existing Kedro pipeline from its Python declarations and two selected configuration
files. The audit parses syntax, lists mapping keys and reports their file and line numbers. It
does not import the project or Kedro, construct datasets, resolve credentials or change files.

## Run from the CLI or Python

Install the optional `kedro-audit` extra in the engine environment. From a development checkout:

```bash
uv sync --locked --extra kedro-audit
uv run notebook-to-kedro project audit-kedro path/to/project --pipeline src/my_project/pipelines/training/pipeline.py
```

Paths are relative to the selected root. The defaults are `create_pipeline`,
`conf/base/catalog.yml` and `conf/base/parameters.yml`. Select alternatives with `--factory`,
`--catalog` and `--parameters`. CLI output is JSON. Both `inspected` and `partial` reports
return zero. Invalid selections, invalid UTF-8 or unreadable files return an error. A missing
selected configuration file has status `absent` in a partial report.

```python
from pathlib import Path

from notebook_to_kedro import KedroAuditRequest, audit_kedro_project

result = audit_kedro_project(
    KedroAuditRequest(
        Path("path/to/project"),
        Path("src/my_project/pipelines/training/pipeline.py"),
    )
)
report = result.to_dict()
```

## Supported declarations

Select a module with imports and one undecorated factory returning an imported `Pipeline`
or `pipeline` call with a literal list or tuple of nodes. Direct imports and local aliases
from `kedro.pipeline` identify the constructors. Node calls accept a callable reference by
name or dotted name, literal inputs and outputs, and an optional literal `name=` argument.
Each binding can be a string, a list of strings, a mapping with literal string keys and dataset
names as values, or `None`. Node ordinals identify source position.

The report links observed producers and consumers of the same literal dataset name when the
observed producer is unique. An incomplete graph can contain edges between observed nodes.
The audit compares `params:group.key` references to flattened literal parameter keys and
recognizes `parameters` as a reference to the whole collection.
[Kedro's parameter documentation](https://docs.kedro.org/en/latest/configure/how_to_use_parameters_and_credentials/)
describes these bindings.

The selected catalog is inspected for named mapping entries. PyYAML syntax events and composed
nodes provide names and line numbers without constructing or exporting values. Missing references
in a partially understood file remain `unknown`. Configured runtime values, other YAML files,
environment overlays, registry discovery, namespacing, dataset factories, transcoding and
dynamic pipeline composition are outside this first contract.

## Interpret the evidence

| Report field | Meaning |
| --- | --- |
| File identity | Relative path, byte count and SHA-256 of the bytes parsed for each available input. |
| Candidate nodes | Literal sequence element count, or null when the factory could not be reconstructed. |
| Nodes, edges and references | Observed node calls and wiring, plus lookups scoped to selected configuration. |
| `inspected` / `partial` | All selected declarations parsed within scope, or some declarations/files unresolved. Both can carry diagnostics. |
| `execution_status: not_run` | Static inspection only. Callable import, runtime configuration validity and behavior require independent checks. |

`KA002` points to unresolved Python declarations. `KA004` records YAML scope gaps.
`KA005` reports a dataset input with neither an observed producer nor a selected catalog entry
when the graph and selected catalog were inspected. `KA006` identifies parameter references absent
from the selected file. `KA007` flags repeated node names or output declarations.

Each input is limited to 128 KiB, the pipeline to 256 node slots, and each binding to 256 names.
YAML parsing is limited to 8,192 events and 32 container levels. Aliases, anchors, explicit tags
and directives are refused. Duplicate or ambiguous names are excluded from lookup. Project-relative
paths with observed links or reparse points are refused. File identities describe the bytes read
individually. The workspace is not locked and the three reads are not atomic.

The synthetic [credit case](../../examples/banking_insurance/credit_default/project.json)
is tested through the current generator and then through this audit. Tests also cover unresolved
factories, malformed YAML, dynamic catalog patterns, missing references, duplicate declarations,
configuration values omitted from reports, and byte-identical repeat inspection.

## Check an architecture profile

Pass an explicit [Kedro architecture profile](../guides/kedro-profiles.md) to compare the
observed pipeline with two conventions from the existing profile schema.

```bash
uv run notebook-to-kedro project audit-kedro path/to/project \
  --pipeline src/my_project/pipelines/training/pipeline.py \
  --architecture-profile examples/kedro_profiles/team_training.json
```

The profile path is relative to the current working directory. With the Python API, call
`check_kedro_audit_profile(result, profile)` using an existing `KedroAuditResult` and a loaded
`KedroArchitectureProfile`. This evaluates the captured declarations without rereading them.

| Rule | Evidence and applicability |
| --- | --- |
| `KP001` 1.0 | Compare each explicit node name with `node_name_prefix`. An implicit name or unresolved node is `unknown`. An empty profile prefix or a fully observed empty pipeline makes the rule `not_applicable`. |
| `KP002` 1.0 | Compare the directory with `pipeline_name` when the selected path has the shape `src/<package>/pipelines/<name>/pipeline.py`. Other layouts yield `unknown`. |

Matches yield `compliant` and observed differences yield `deviation`. Prefix matching is case
sensitive. The findings contain rule identity/version, expected/observed values, reasons and
node ordinals/lines when available. They are scoped to declared node names and the selected
path. Callable names, registry keys and runtime names remain outside these rules.

The optional CLI `profile_check` section binds findings to the factory, pipeline SHA-256 and
normalized profile SHA-256. It stays separate from source-audit diagnostics and status. The
command returns zero when it produces a report, including reports with deviations or unknowns.
Invalid profile files fail through the existing profile loader. With no profile flag, the
original audit report is unchanged.

## Review a node-prefix correction

The first correction plan addresses `KP001` on one literal factory. It prepends the selected
profile's prefix to explicit node names that differ from the convention. The factory must
be fully resolved and all node names must be distinct, explicit and composed of ASCII letters,
digits, underscores, dots or hyphens. Names are limited to 256 characters before and after the
change. A proposed name that collides with another existing or proposed name blocks the plan.
A changed name must be a plain single- or double-quoted literal on one line. An already-prefixed
name is left alone. Selecting a profile with no prefix is refused.

```bash
uv run notebook-to-kedro project plan-kedro-prefix path/to/project \
  --pipeline src/my_project/pipelines/training/pipeline.py \
  --architecture-profile examples/kedro_profiles/team_training.json
```

The JSON preview includes ordered changes, a unified diff, hashes of the original and candidate
bytes, and the normalized profile hash. Reconstructing the candidate must yield the same node
declarations with only the expected names changed. Actual edits are byte insertions inside name
literals, so quoting, Unicode text, line endings and an original UTF-8 BOM are preserved.
The diff is a line-based review view. The candidate hash identifies the exact replacement bytes.
Both commands require a selected Python file and profile. They do not read YAML.

To retain the reviewed candidate, pass the returned `plan_sha256` to the export command.

```bash
uv run notebook-to-kedro project export-kedro-prefix path/to/project \
  --pipeline src/my_project/pipelines/training/pipeline.py \
  --architecture-profile examples/kedro_profiles/team_training.json \
  --approved-sha256 <plan_sha256> --output path/to/review
```

Export recomputes the plan and verifies the reviewed identity before writing. Use a new directory
disjoint from the inspected project. The review bundle contains `plan.json`, `changes.diff`, and
the replacement pipeline under `candidate/` at its original relative path. The original project
retains its files. The bundle contains only the replacement and evidence. It is not a complete
runnable Kedro project. A repeated plan over the candidate produces `no_changes` and cannot be
exported again.

The Python API exposes `KedroPrefixRequest`, `plan_kedro_node_prefix` and
`export_kedro_node_prefix`. The latter requires `approved_sha256=` from the reviewed plan.
The hash binds content and relative selection, while output is selected separately.

Named CLI selections, hooks, external references, callable names and runtime behavior of arbitrary
projects are outside the evidence. Node names are observable configuration, so review those
consumers before integrating the candidate. A trusted synthetic integration test compares the
original and candidate Kedro runs with the same data bindings. There is no in-place apply operation.
