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
