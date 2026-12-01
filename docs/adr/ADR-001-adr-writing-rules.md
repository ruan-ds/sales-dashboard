# ADR-001: Writing rules for project ADRs

- Status: Accepted
- Date: 2026-08-24

## Context

The project uses ADRs as technical records of changes rather than tutorials.
Each new record needs a consistent structure so readers can quickly understand
the decision, its motivation, and its relationship to the existing architecture.

## Decision

Adopt these writing rules for ADRs in this repository:

- Number ADRs consecutively starting at `000`, without gaps.
- Use numbered, descriptive filenames, replacing characters incompatible with the
  filesystem with hyphens. Use the title format `ADR-XXX: Decision description`.
- Begin each document with a single `#` heading.
- Use `##` headings only for the main sections: `Context`, `Decision`, and
  `Consequences`.
- Use `###` only for subsections within those sections when needed.
- Avoid `####` and deeper levels in ordinary ADRs. Any exception must be justified
  by a specific documentation need.
- Record technical changes and their motivation. Avoid tutorial language and
  step-by-step descriptions of user workflows.
- Where appropriate, reference implemented files, relevant commits, and related ADRs.
- Keep the text concise and focused on the decision: why it was made, what changed,
  and what impact it had.

Use ADR-001 to review existing ADRs that do not follow this structure, especially
when they are updated or a related architectural decision is recorded.

## Consequences

ADRs become quicker and more predictable to read, and decisions are easier to
trace to their implementation. New records follow a consistent structure, reducing
style differences and making documentation easier to maintain. Older ADRs may
need structural updates when reviewed.
