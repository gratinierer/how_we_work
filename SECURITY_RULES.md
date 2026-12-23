# Security rules

<!-- Hard rules the Security axis of /review-code checks. -->

Last reviewed: 2026-12-04

## Secrets

1. No secret is committed: tokens, passwords, API keys, private keys,
   credentials files or `.env` contents. Secrets come from the environment or
   an untracked file that `.gitignore` covers.
2. Per-machine settings (`.claude/settings.local.json`, `.env`, `.env.*`) stay
   gitignored and are never staged.

## Published content

3. Anything published — rendered videos and GIFs, the README, docs, and
   GitHub issue or PR text — contains no personal or account data: no
   usernames, emails, GitHub owner names, account IDs or ARNs, absolute home
   paths, or hostnames. The repo name alone is allowed, and so is this repo's
   own URL (which carries the owner) on the video's end card, in the movie's
   values file that feeds it, in the README and in the tracker docs
   (`docs/agents/`, `.stories/`). The project contact address
   `watchdog@botrefugium.com` is allowed on the video's end card, in the
   values file that feeds it and in the tracker docs (`docs/agents/`,
   `.stories/`), and so is the `botrefugium.com` domain in the tracker docs.
   For the children's workshop published from `kinder-werkstatt/`, its target
   repo's address (which carries the owner) is allowed in that repo's README,
   and the licensor's name in `LICENSE` and in the `owner` field of
   `.claude-plugin/marketplace.json`. The address of a third-party open-source
   project is allowed in a source credit.
4. Generated public assets pass an automated scrub check before they are
   written. A check that finds a forbidden value fails; it never just warns.
5. Values that identify the machine or the person (git user, remote owner)
   may be read at run time to check against, but are never written into a
   committed file or an output, except this repo's own URL where rule 3
   allows it.

## Dependencies and code execution

6. Every dependency is pinned with a lock file that records hashes, and comes
   from its official registry (PyPI for Python). No `curl | sh`, no unpinned
   downloads, no vendored binaries without their licence.
7. Downloaded files and archives are untrusted data: they are never executed,
   imported or used as a working directory for an interpreter.
8. Scripts and tests need no `sudo`, open no network connection beyond
   dependency installation, and send no telemetry.
