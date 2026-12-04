Label: ready-for-agent
Blocked by: 14

# 15: Refresh: real values in, re-render, one more review

## What to build

Once every other ticket is done, the plan values are swapped for this story's real ones and the movie is re-rendered, so it is honest about its own run (spec: "Order of work" step 5; 03 answer). This is the story's last ticket, by the user's decision.

## Acceptance criteria

- [ ] S9–S11 values copied from the story's real logs into the values file, marked `source: logs` with an `as_of` date
- [ ] The scrub check passes; the video and the GIF are re-rendered
- [ ] One more `/review-code` covers the refresh commit
- [ ] The re-rendered GIF is committed
