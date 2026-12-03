# ADR 0033 - Review one literal node-prefix correction

[Documentation index](../README.md)

Date: 2026-12-03

## Context

The selected-pipeline audit can identify an explicit node name that violates a chosen prefix.
Applying a project-wide rename would require evidence about registration, selection, logging,
hooks and external consumers of that name.

## Decision

Reuse the audit parser's literal locations to preview prefix insertions in one selected factory.
Require explicit unique node names and simple changed literal tokens. Reject unresolved declarations
and collisions. Reconstruct the changed pipeline declarations and compare them against the expected
names and original bindings. Bind the plan to source, candidate and profile identities.

Export only the reviewed replacement file and evidence. Recompute the plan against current input
and require the reviewed hash. Use the existing writer to publish to a new disjoint directory.

## Consequences

The first correction is reviewable and repeatable on selected bytes. It establishes a boundary
for future supported corrections without applying edits to the project. Larger copies, tracking
of node-name consumers and patch application require separate evidence and decisions.
See the [correction reference](../reference/kedro-audit.md#review-a-node-prefix-correction).
