Label: ready-for-agent
Blocked by: 04

# 05: Scrub check: the render refuses forbidden text

## What to build

The render fails when the scene file, the values file or any caption contains a forbidden pattern, so nothing private is ever published (spec: "Scrub check"; 03 answer).

## Acceptance criteria

- [ ] The render exits non-zero and names the offending field for each forbidden class: usernames, emails, the GitHub owner, account IDs or ARNs, absolute paths, commit hashes, finding texts, timestamps
- [ ] Allowed text passes: skill and file names, shortened ticket titles, `#2`, model family names, the bare `$ ` prompt
- [ ] A test per forbidden class and one for the allowed set, through the render command
- [ ] The real scene and values files pass
