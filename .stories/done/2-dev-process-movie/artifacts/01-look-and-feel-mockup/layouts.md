# Two layouts for the human's-eye view

Both show the same key scene, **S10 review-code climax**, so they compare
like for like. The storyboard's other stills are drawn in layout A.

## Layout A: split screen

The monitor is split for the whole movie: the human's terminal on the left,
the bots' workshop on the right. The story folder sits in the workshop's
corner and fills up with file cards.

```
+-------------------------------------+--------------------------------+
| review-code since <base>            |             [o_o]              |
|  Standards  ...                     |          .:   :   :.           |
|  Spec       ...                     |        .:     :     :.         |
|  Security   ...                     |     (R)      (R)      (R)      |
|                                     |   Standards  Spec   Security   |
|  three reviews in parallel          |     |  report cards fly back   |
|                                     |     +------> [o_o] <------+    |
|                                     |   ## code-review.md            |
+-------------------------------------+--------------------------------+
```

- **For:** cause and effect stay side by side (the human types left, bots
  react right); simple to render, every scene uses the same grid; easy to
  read at 800 px when each half keeps ≤ 40 columns.
- **Against:** the terminal half is idle while bots work; less "movie", more
  diagram; each half has only 400 px in the GIF.

## Layout B: full-screen terminal, camera dives into the machine

The monitor shows only the terminal. When the agents take over, the bots
pop out of the terminal as overlays, or the camera zooms "into" the
machine to a workshop scene, and zooms back out to the terminal for each
human beat.

```
 Beat 1: terminal, full screen              Beat 2: zoom into the machine
+----------------------------------+       +----------------------------------+
| sfa $                            |       |              [o_o]               |
| review-code since <base>         |  ==>  |           .:   :   :.            |
|   Standards  ...                 | zoom  |         .:     :     :.          |
|   Spec       ...    [o_o] pops   |       |      (R)      (R)      (R)       |
|   Security   ...    out of the   |       |   Standards   Spec   Security    |
|                     cursor       |       |   (diff pages float between)     |
+----------------------------------+       +----------------------------------+

 Beat 3: zoom back out, report cards land as terminal rows
+----------------------------------+
|  Axis       Findings             |
|  Standards  [R] 1  <- card lands |
|  Spec       [R] 0                |
|  Security   [R] 0                |
|  ## code-review.md               |
+----------------------------------+
```

- **For:** the whole 800 px width per shot, so bigger bots and text; feels
  more like a film; the zoom makes "the work happens inside the machine"
  literal.
- **Against:** the human's screen and the bots are never seen at once, so
  the link between a typed "y" and the work it starts relies on the
  transitions; more frames and motion, so a bigger GIF (harder to stay
  ≤ 8 MB); each zoom costs ~1 s of the 60 s GIF budget.
