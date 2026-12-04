Label: ready-for-agent
Blocked by: 05, 14

# 15: Refresh: real values in, re-render, one more review

## What to build

Once every other ticket is done, the plan values are swapped for this story's real ones and the movie is re-rendered, so it is honest about its own run (spec: "Order of work" step 5; 03 answer). This is the story's last ticket, by the user's decision, so the story is not closed yet when it runs: the values are taken from the logs as they stand then. The human verdicts 06 and 12 split `/implement-story` into three runs (04–05; 07–11; 13–15), and a run reviews only after its last ticket and closes tickets only after that review, so when this ticket runs, tickets 13–14 are merged but neither reviewed nor closed. S10 therefore shows the newest finished `/review-code` in `code-review.md` (the run over 07–11), and S11 shows `issues/done/` as it stands then, with 13–15 still in progress. The end card's note that the last run's review is not shown covers this. If that review's fixes change the scene or values file, each such fix re-renders and re-commits the GIF in the same commit, so the committed GIF always matches the source.

## Acceptance criteria

- [ ] S9–S11 values copied from the story's real logs, as they stand when this ticket runs, into the values file, marked `source: logs` with an `as_of` date
- [ ] The scrub check passes; the video and the GIF are re-rendered
- [ ] The last run's `/review-code` (over 13–15) covers the refresh commit
- [ ] The re-rendered GIF is committed
