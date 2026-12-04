Label: ready-for-agent
Blocked by: 04

# 05: Scrub check: the render refuses forbidden text

## What to build

The render fails when the scene file, the values file or any caption contains a forbidden pattern, so nothing private is ever published (spec: "Scrub check"; 03 answer).

## Acceptance criteria

- [ ] The render exits non-zero and names the offending field for each forbidden class: usernames, emails, the GitHub owner, account IDs or ARNs, hostnames and URLs, absolute paths, commit hashes, finding texts, timestamps
- [ ] This repo's URL, held in the values file, passes on the video's end card only, and only when it equals the `origin` remote's URL; anywhere else, and any other URL, fails (rule 3)
- [ ] Allowed text passes: skill and file names, shortened ticket titles, `#2`, model family names, the bare `$ ` prompt
- [ ] The username and GitHub owner come from `git config user.name` and the `origin` remote's owner, read at render time by the scrub check only, never written into the repo; when either is unavailable the check says so and still runs the other classes
- [ ] A test per forbidden class and one for the allowed set, through the render command, with the username and owner passed as a fixture list instead of git
- [ ] The real scene and values files pass
