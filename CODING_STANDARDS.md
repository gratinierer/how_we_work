# Coding standards

<!-- Repo-specific conventions the Standards axis of /review-code checks against. The codebase-design skill's MINIMAL-CHANGE.md applies everywhere; add only what is specific here. -->

Last reviewed: 2026-12-04

## Tooling

1. Python code runs through `uv` (`uv run <script>`). Dependencies are pinned
   in the script's PEP 723 header or a `pyproject.toml`, with a committed lock
   file (`uv lock` / `uv lock --script`). No `pip install`, no system packages,
   no tool that the devcontainer doesn't already provide.
2. Shell scripts start with `#!/usr/bin/env bash` and `set -euo pipefail`, and
   use paths relative to the repo root (`cd "$(dirname "$0")/.."`), never
   absolute paths.

## Checks and tests

3. `scripts/check` is the one check command. Every new test suite or linter
   is wired into it. It prints nothing on success and only the failing step's
   output on failure.
4. Tests drive the highest seam the spec names (for the movie: the render
   command and its outputs), not internal functions, so internals can change
   without touching tests.
5. Tests are fast and offline: small fixtures, no network, no dependence on
   the machine's git config, user or clock.

## Determinism

6. Generated artifacts (renders, GIFs, data) are reproducible: the same
   committed inputs give byte-identical output on any machine. No wall-clock
   time, random seeds without a fixed value, or environment-dependent values
   in anything that is drawn or written.
7. Generated files are committed only where a document embeds them (such as
   the README GIF). Other outputs go to a gitignored folder.

## Documents

8. Story documents follow `docs/agents/issue-tracker.md`; code comments don't
   restate them. A decision lives in the story's `spec.md` or an ADR, not in a
   comment.
