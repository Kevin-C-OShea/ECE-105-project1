# Part 4: does a falling inertia weight help?

Your name:

## The results

Paste the table that `python compare.py` prints:

```
(paste here)
```

The convergence of both swarms on the four functions:

![Convergence of Swarm and LinearInertiaSwarm](compare.png)

## Discussion (200 to 300 words)

Your interpretation of your numbers, in your own words: an AI tool may criticize your draft, but it
may not write it. Answer these questions:

1. On which functions does `LinearInertiaSwarm` end closer to the minimum than `Swarm`? On which is
   it no better, or worse?
2. Do the mean, the median, and the success rate tell the same story? Where they disagree, find the
   runs that cause it (look at the final gaps, seed by seed), and say which number you trust and why.
3. In the plot, when does each swarm make most of its progress? Connect that to the inertia weight:
   0.729 at every step for `Swarm`, and 0.9 falling to 0.4 for `LinearInertiaSwarm`.
4. Is 20 runs enough to be sure? What experiment would make you more confident?

A mixed or negative result, reported honestly and explained, earns full credit.
