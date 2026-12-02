# Contributing

Contributions are welcome. Preserve the dashboard's existing behavior, utilities,
and visual identity. Prefer focused fixes, documentation improvements, and quality
improvements; discuss new features or substantial changes before implementing them.

## Before submitting

- Read the [public license](LICENSE), [contributor agreement](CLA.md), and
  [commit conventions](docs/adr/ADR-000-commit-conventions.md).
- Describe the problem, the change, and how it was verified.
- Run `python -m unittest discover -s tests -v` in the environment described in
  [README.md](README.md). Add regression coverage when changing existing behavior.
- Disclose any third-party material and its license.
- Explicitly accept CLA version 1.0 using its acceptance statement and identify
  the covered commits. Acceptance must be recorded before the contribution is merged.

The CLA allows incorporation and alternative commercial licensing; it does not
transfer your ownership or create equity, partnership, or an automatic right to
payment. Do not submit work you are not authorized to license on those terms.

Keep functional changes separate from formatting. Under ADR-000, run Ruff and
Black after code review approval, then commit formatting separately if it changes
files. Use English commit messages with a type and scope.

Reports and suggestions are welcome without the CLA. If an issue contains code or
other protected material intended for incorporation, the required permissions must
be established before it is included. The maintainer must not assume acceptance
from an issue, a pull request, or an informal comment alone.

## Review tools

With the project's virtual environment activated, install the development tools:

```sh
python -m pip install black ruff
```

After code review approval, run the checks and formatting required by ADR-000:

```sh
python -m ruff check .
python -m black .
```

If formatting changes files, commit those changes separately. These are development
tools; the dashboard's runtime dependencies remain in `requirements`.
