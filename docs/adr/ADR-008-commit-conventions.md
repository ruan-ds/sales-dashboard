# ADR-008: Commit conventions

- Status: Defined

## Context

The project needs consistent commit conventions to make changes traceable and
straightforward to review.

## Decision

Use Black for Python formatting and Ruff for linting. For JSX and HTML files, use
Prettier for formatting and ESLint for linting. Apply these checks as part of the
versioning workflow, with formatting performed after review approval.

Commit types:

- `chore`: Create or maintain project structure.
- `feat`: Add functionality.
- `fix`: Correct an error.
- `refactor`: Refactor existing code.
- `docs`: Change documentation only.
- `test`: Add or change tests.

Commit messages must be written in English, use general wording, and be lowercase
except for acronyms and proper names. A scope is mandatory and must identify the
affected area.

Format: `type(scope): message`

Example scopes: `auth`, `appointments`, `users`, `clinics`, `models`, `schemas`,
`services`, `api`, `core`, `docker`, `adr-00x`, `readme`.

Examples:

- `feat(appointments): add appointment creation endpoint`
- `fix(auth): correct token expiration validation`
- `docs(adr-006): update package manager from NPM to Bun`
- `chore(docker): add postgres service to compose`

The workflow requires an initial staged commit followed by code review. After
review approval, run linting and formatting, stage the resulting changes, and
record a separate formatting commit such as
`chore(scope): apply formatting after review`.

The original command examples are `bun run lint` or `poetry run ruff check` for
linting, and `bun run format` or `poetry run black .` for formatting. These are
workflow examples, not a requirement to adopt Bun or Poetry in this repository.

Formatters (Black, Ruff, Prettier, ESLint) must run **after code review is approved**.
Running them earlier adds cosmetic changes to the review diff and obscures the
substantive changes.

See [ADR-010](ADR-010-adr-writing-rules.md) for the document structure used here.

## Consequences

- Consistent version control conventions.
- Easier identification and tracing of repository changes.
- Good development practices.
- Review diffs free of automatic formatting noise.
