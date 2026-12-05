# Conversion source accounting

[Documentation index](../README.md)

Status: initial deterministic API/use-case guard implemented. Audit schema `1.0` is separate
from existing facts/planning and benchmark artifact schemas. No notebook code is executed.

## Inspect an audit

```python
from notebook_to_kedro import analyze_notebook_path, audit_conversion_source, plan_notebook_path

path = "tests/fixtures/notebooks/file_backed_training.ipynb"
facts = analyze_notebook_path(path)
plan = plan_notebook_path(path)
audit = audit_conversion_source(facts, plan)
print(audit.to_json())
```

The immutable result records schema version, supplied notebook path/SHA-256, a SHA-256 of
the plan's sorted compact dataclass JSON, ordered statement dispositions and diagnostics.
`complete` means these source-accounting and limited static checks passed, not full semantic,
environment, business or production validation. The audit performs no provider/filesystem I/O
and does not import source libraries. Acquire facts from the trusted analyzer; supplied facts
are not independently re-read or authenticated by this function.

Every parsed top-level statement receives one record with its cell/statement IDs, claimed
destinations and a reason:

| Disposition | Meaning |
| --- | --- |
| `task` | Claimed by one task; its ordered source AST and provenance are checked separately. |
| `module_import` | Preserved as an ordered shared import, without a second task claim. |
| `catalog` | Exact supported CSV relocation, with one matching catalog entry. |
| `unhandled` | No single supported destination; conversion must be rejected or explicitly supported later. |

Unparsed/blocked source cannot produce a complete audit just because it has no statements.
No implicit exclusion policy or human approval is inferred from a passing audit.

## Generated node documentation and annotations

Published `nodes.py` wrappers include Google-style `Args`, `Returns`, conditional `Raises`
and `Notes` sections. They document source task/cell provenance, ordered outputs and the
number of preserved source assertions. These are interface metadata around the unchanged
source-derived instructions and terminal return; they do not replace the source audit.

All wrapper arguments and returns have quoted annotations. Scalar parameter defaults supply
provisional `bool`, `int`, `float` or `str` hints. Inputs and individual outputs of unknown
runtime type use `typing.Any`; multiple outputs use an ordered tuple and no outputs use
`None`. Container/null parameter defaults remain `Any`. These gaps are explicit: the engine
does not execute source, infer DataFrame schemas or estimator classes, check overrides or
claim that the delivered project passes strict type checking. Source-owned modules and their
existing annotations/docstrings remain unchanged. Private standard-library annotation imports
avoid identifiers already present in the rendered source and profile names.

An optional [explicit notebook type contract](node-types.md) replaces selected dataset gaps
with operator-declared scalar, pandas/NumPy or sklearn types. It requires original source
facts, a matching notebook hash and current dataset membership. Annotations follow actual
producer/consumer bindings, including versioned redefinitions. Added runtime imports are fixed;
analysis still imports no ML libraries. The declaration report retains untyped gaps and
unverified runtime status; neither declarations nor annotations establish actual value types.

Optional runtime class enforcement adds generated decorators and a stdlib helper outside the
source instruction bodies. It deliberately rejects incompatible declared classes before/after
source calls, while preserving source ASTs, result identity and original exceptions for inputs
that pass those boundaries. Annotation-only/default conversion and strict provider validation
remain unchanged. Prepared checks do not establish source completeness, schema correctness or
execution consent; see the [runtime contract](node-types.md#optional-runtime-class-enforcement).

Type schema 1.1 additionally prepares declared column/dtype metadata checks without deriving
constraints from source or rewriting instructions. Class checks precede associated metadata
checks; stricter boundaries may intentionally fail before a source assertion on incompatible
inputs. Such opt-in expectations remain separate from original regression/evaluation evidence.
No metadata mismatch triggers coercion, reordering or an alternate reader option.

Assertions in business nodes are copied from the source, including conditions, messages and
order. Their docstrings identify `AssertionError` and warn that Python `-O` disables them.
Other source/library exceptions propagate. Replacing a source assertion with an explicit
`ValueError`/domain exception changes behavior and belongs to a separately reviewed refactor;
faithful conversion performs no such repair. Assertions in delivered pytest tests remain
normal test checks and do not substitute for runtime data validation.

The lower-level `render_node_function` and optional provider proposal contracts retain their
strict, undocumented/unannotated V1 wrappers. Metadata is added only by the shared project
renderer after source/plan validation. Provider validation still rejects added documentation,
annotations or changes to instructions; no proposal acceptance rule is weakened.

## Checks and diagnostics

| Code | Blocking condition |
| --- | --- |
| `SA000` | Source analysis has blocking diagnostics. |
| `SA001` | Existing plan validation fails or the notebook path differs from supplied facts. |
| `SA002` | Original statements are unhandled/duplicated or task statement references are unknown. |
| `SA003` | Task source AST, statement order or cell provenance differs from declared source. |
| `SA004` | Catalog relocation is not one-to-one with exact supported pandas loading. |
| `SA005` | Ordered shared imports differ from source. |
| `SA006` | Declared inputs lack earlier task/catalog producers, source dependency inputs are missing, outputs are not source writes, or source names are unresolved. |
| `SA007` | Selected parameter values differ from deterministic extraction, or task/argument/source-cell bindings are inconsistent. |
| `SA008` | Mixed-cell promotion cannot preserve the required import/CSV preamble, first read, source task order or linear data chain; unsupported retained CSV readers and catalog reloads also block. |
| `SA009` | A recognized Pipeline component alias is read after fitting across task boundaries that can detach its fitted state through memory copies. |

Catalog relocation supports a single ordinary assignment from an earlier bound pandas import,
with exactly one positional literal local path and no reader keywords/unpacking. Compare dataset
type, copied filepath and source filepath with the current renderer's convention. Rebinding the
reader alias, reader options, remote URIs and multiple catalog claims cannot silently pass.
Supported mixed cells use the separate ownership/order checks below. A loader kept wholly in
an unchanged legacy task remains a code statement; accounting
does not make its runtime paths portable or invent a catalog connector.

Parameter checks reuse the current deterministic extraction rules. Hybrid task/parameter prefixes
may change, but selected source cell/suffix/value evidence and task argument bindings must match.
This is not an independent proof that every relevant business parameter has been extracted.

Graph checks use source name-flow facts and the plan's ordered interfaces. Internal dependencies
inside a merged task remain internal. The renderer separately versions the first rewrite of a
catalog-backed variable and rejects generated dataset names with multiple producers.

## Enforcement and boundaries

`plan_notebook_path` audits the returned deterministic/injected/hybrid proposal. Passing plans
are unchanged; failures add blocking diagnostics visible in the ordinary conversion report.
CLI generation then refuses them before output publication. Low-level `plan_tasks` and provider
APIs remain proposal-building boundaries, not source-completeness guarantees.

Direct callers can request the same guard when generating a supplied plan:

```python
from notebook_to_kedro import generate_kedro_project

generate_kedro_project(plan, "generated/checked_project", source_facts=facts)
```

Without `source_facts`, the generator still enforces plan validation, compile-only preflight,
target graph checks and the shared writer, but cannot establish completeness against an absent
source. Do not consume serialized audit results as approval; recompute from the current supplied
facts/plan. The fingerprint includes diagnostics, so changing a plan also changes audit identity.

Unsupported standalone side effects/assertions and unsafe mixed cells remain rejected.
The bounded mixed-cell extension below separates only leading imports/catalog instructions;
it does not split arbitrary business blocks, model object identity/aliasing or all nested scopes, prove
safe import hoisting/side-effect ordering, lock changing files, validate data schemas, generate
project tests or replace behavioral comparison. See [ADR 0004](../decisions/0004-shared-engine-and-local-interface.md)
and the [roadmap](../product/roadmap.md) for the next functional-block/Python slice.

## Fitted Pipeline aliases

Added on 2026-11-21, SA009 conservatively rejects a bounded object-identity hazard exposed by
the [nested financial corpus](../evaluation/nested-financial-models.md). For example, a named
preprocessor created in one task, passed as a step to a Pipeline fitted in another, and later
read through its original name can remain unfitted in Kedro because memory datasets copy it.
Reading the fitted component through the returned model (`model.named_steps[...]`) avoids that
particular external alias. The tool reports the risk; it does not rewrite user code.

The pure scan resolves source-ordered imports and direct aliases for `sklearn.pipeline.Pipeline`
and `make_pipeline`, literal step lists/tuples, named assignments and direct named `fit`,
`fit_transform` or `fit_predict` calls. It follows the actual proposed task ownership, not cell
boundaries or generated names. If construction and fitting share a task, local component use
and components exported from that task retain eligibility. If construction and fitting are
separate, even a separately loaded prototype used within the fitting task can be detached.
Direct rebinding, valueless annotations and immutable disabled/passthrough values are handled.

This detects a potential unsupported dependency on shared fitted state, not a proof that the
source succeeds or that every flagged access reads learned attributes. Caching/cloning options,
custom factories, dynamic step containers, chained calls, control-flow-dependent aliases,
nested wrappers and arbitrary object graphs are not interpreted. Absence of SA009 is not a
general alias or equivalence guarantee. No source library is imported or executed, no copy
policy is changed and the existing facts/planning/audit schemas remain unchanged. As with the
other source checks, direct low-level generation needs `source_facts` to recompute this audit.
See [ADR 0025](../decisions/0025-fitted-pipeline-alias-guard.md).

## Loop bindings

The analyzer distinguishes external reads from names bound earlier in the current iteration
of a bounded procedural loop. It retains the full loop AST in the containing task. The planner
omits iteration targets and other loop-only assignments from node outputs. The independent
audit rejects a proposed output without an unconditional source write in the task and
continues to block unresolved reads. A loop that may only rebind a name from an earlier cell
requires explicit treatment if later code consumes that name. Standalone effects still need
an accounted destination.

## Procedural mixed cells

The historical notebook path accepts ordinary code cells without user-defined functions. Added
on 2026-11-19, a bounded extension handles cells that combine imports, a CSV assignment and
business statements. It uses derived planning views; original NotebookFacts, cell IDs, statement
IDs, source spans and raw notebook bytes remain unchanged. No source cell is synthesized.

Shared imports and supported CSV statements are removed only from the proposed task's ownership
and source; remaining statements stay in their original cell and order, with the same AST.
Business writes, calls and boundary inputs are derived from those retained statements. An
in-cell rewrite such as df = df.dropna() receives the catalog df as an input and exports the
rewritten df; the existing renderer assigns a distinct dataset version. A promoted CSV read
must feed the first business task even if overwritten/ignored, so its load is not lost.

The independently recomputed audit requires all shared imports first, then at most one catalog
CSV load, then business tasks forming a source-ordered data chain. Imports after CSV loading,
imports/readers after business statements, reversed or independent tasks and repeated raw catalog
loads are blocked by SA008. An explicit business rewrite can feed the existing intermediate
dataset instead. CSV calls left inside a newly mixed task are rejected, including nested/dynamic
readers. Unsupported promoted options still fail SA004; no option is dropped or replaced.

This extends earlier blocked mixed cases. Previously supported unmixed plans retain their output.
Low-level planning views remain proposals; high-level planning enforces accounting, and direct
generation can pass source_facts for the same audit. Facts/planning/audit wire schemas remain 1.0.
This is not arbitrary control-flow, alias, side-effect or library analysis. See
[ADR 0024](../decisions/0024-procedural-mixed-cell-ownership.md).
