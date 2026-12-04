Label: ready-for-agent
Blocked by: 05, 14

# 15: Refresh: real values in, re-render, one more review

## What to build

Once every other ticket is done, the plan values are swapped for this story's real ones and the movie is re-rendered, so it is honest about its own run (spec: "Order of work" step 5; 03 answer). This is the story's last ticket, by the user's decision, so the story is not closed yet when it runs: the values are taken from the logs as they stand then. S10 shows the `/review-code` that covered tickets 04–14, and S11 shows the close as it is about to happen (every other ticket in `issues/done/`). The end card's note that the refresh commit's own review is not shown covers this ticket.

## Acceptance criteria

- [ ] S9–S11 values copied from the story's real logs, as they stand when this ticket runs, into the values file, marked `source: logs` with an `as_of` date
- [ ] The scrub check passes; the video and the GIF are re-rendered
- [ ] One more `/review-code` covers the refresh commit
- [ ] The re-rendered GIF is committed
