# ADR 0032 - Audit one existing Kedro pipeline statically

[Documentation index](../README.md)

Date: 2026-12-03

## Context

Existing source planners turn notebook or explicit workflow facts into a new Kedro project.
The first existing-project operation needs facts about declarations already present in a Kedro
project. Project bootstrap would import unknown code and make the result depend on the execution
environment. Static inspection needs a scope that callers can review and reproduce.

## Decision

Select one Python factory, a catalog file and a parameter file. Use a bounded AST subset to
recover constructor bindings, node references and literal data edges. Capture source locations
and SHA-256 identities, preserve incomplete observations and distinguish missing references in
selected configuration from unresolved references. Expose the result through Python API and CLI.

Use PyYAML as an optional extra and parse events and composed nodes without constructing values.
This keeps core installation small and avoids maintaining a second YAML parser. Limit bytes,
events and depth. Omit configuration values from the report and avoid evaluating interpolation,
the registry, hooks, application imports or data sources.

## Consequences

The first report supplies declarations for later naming and layout checks. Dynamic constructs,
environment overlays and runnable behavior require separate evidence. Policy definitions, patch
application, project-wide discovery and a shared representation need working consumers of their
own. See the [audit reference](../reference/kedro-audit.md).
